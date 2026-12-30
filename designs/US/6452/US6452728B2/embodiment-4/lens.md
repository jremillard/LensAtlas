# Wide projection lens with a long space behind it, 11.8 mm, F/3, embodiment 4

- lens: US6452728B2/embodiment-4
- source: US6452728B2
- example: Embodiment 4, table 7 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.84
- f_number: 3.0
- half_field_deg: 40.7
- magnification: -0.013333
- wavelength_um: 0.5876
- reading: AI

## Description

A wide projection lens for a projector with three liquid crystal panels, by Mitsubishi. The long
space behind the lens has room for the prism that joins the three colors. The two plastic aspheric
lenses, the first and the last, have almost no power on the axis, so the picture stays sharp when
they get warm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 858.55 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -523.6556 | 4 | 1.491000/57.562 | asphere |
| 2 | 514.0728 | 0.3106203 | air | asphere |
| 3 | 32.11425 | 4.897889 | 1.815500/44.54 |  |
| 4 | 18.13915 | 9.891571 | air |  |
| 5 | 615.953 | 1.867131 | 1.516800/64.2 |  |
| 6 | 38.07008 | 4.872353 | air |  |
| 7 | -55.8922 | 10.76093 | 1.952500/20.36 |  |
| 8 | -158.9936 | 33.43624 | air |  |
| 9 | 27.15409 | 1.71539 | 1.846660/23.78 |  |
| 10 | 65.88343 | 1.703782 | 1.835000/42.98 |  |
| 11 | 389.4769 | 1.885492 | air |  |
| 12 | infinity | 10.1411 | air | stop |
| 13 | -34.59501 | 7.346158 | 1.434250/95 |  |
| 14 | -20.98952 | 1.303026 | air |  |
| 15 | -16.54598 | 1.698124 | 1.806450/24.4 |  |
| 16 | 16.54598 | 5.182819 | 1.784696/26.3 |  |
| 17 | 173.9901 | 0.2414552 | air |  |
| 18 | 35.77961 | 8.228911 | 1.455999/90.3 |  |
| 19 | -29.56398 | 0.734205 | air |  |
| 20 | 38.65487 | 5.236639 | 1.516800/64.2 |  |
| 21 | -96.22279 | 0.312764 | air | asphere |
| 22 | 83.18422 | 3.34 | 1.491000/57.562 | asphere |
| 23 | -137.8496 | 5.03 | air | asphere |
| 24 | infinity | 26 | 1.516800/64.2 |  |
| 25 | infinity | 3 | air |  |
| 26 | infinity | 2.74 | 1.471693/65.85 |  |
| 27 | infinity | 1.552387 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 32.79982 | 3.5020967E-05 | -8.659474E-08 | 1.2542213E-10 | -6.6214841E-14 | -1.0583201E-17 | 2.1834647E-20 |
| 2 | -3.143952 | 3.8128909E-05 | -1.3036009E-07 | 2.3490044E-10 | -1.595244E-13 | -2.3343029E-18 | 3.3386459E-20 |
| 21 | 5.656857 | 5.7780988E-08 | 5.0172158E-09 | 5.67066E-12 | 1.4116746E-14 | 0 | 0 |
| 22 | -96.65446 | 1.8810461E-06 | -1.372124E-07 | -1.4116834E-10 | 2.6262719E-12 | -9.9308871E-15 | 1.4447615E-17 |
| 23 | -2.165457 | 3.4512883E-06 | -3.2416442E-08 | -4.9537585E-10 | 3.3877491E-12 | -9.6148395E-15 | 1.1066089E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.84 | mm | 0.0474 | printed | Table 11 |
| magnification | magnification |  | -0.013333 |  | 5.33e-05 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no distance for the last space.
- Table 11 prints the back focal length as 28.40 mm. Traced for an object at infinity, from surface
  23 and without the prism and the plate, it is 28.43 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
