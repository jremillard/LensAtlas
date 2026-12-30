# Wide projection lens with a long space behind it, 11.8 mm, F/3, embodiment 2

- lens: US6452728B2/embodiment-2
- source: US6452728B2
- example: Embodiment 2, table 3 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.78
- f_number: 3.0
- half_field_deg: 40.8
- magnification: -0.01328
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
- Half field: 40.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -523.6556 | 4 | 1.491000/57.562 | asphere |
| 2 | 514.0728 | 0.3460913 | air | asphere |
| 3 | 32.46232 | 5.741718 | 1.815500/44.54 |  |
| 4 | 17.70302 | 7.509995 | air |  |
| 5 | 61.35029 | 1.513102 | 1.516800/64.2 |  |
| 6 | 28.64692 | 5.370549 | air |  |
| 7 | -62.80119 | 15.68162 | 1.952500/20.36 |  |
| 8 | -591.8352 | 29.28073 | air |  |
| 9 | 27.42022 | 2.96639 | 1.846660/23.78 |  |
| 10 | 523.2012 | 1.640253 | 1.835000/42.98 |  |
| 11 | 239.0524 | 0.4799632 | air |  |
| 12 | infinity | 10.7825 | air | stop |
| 13 | -36.80036 | 8.578273 | 1.670030/47.11 |  |
| 14 | -21.68061 | 0.8112146 | air |  |
| 15 | -17.80312 | 1.499474 | 1.806450/24.4 |  |
| 16 | 17.80312 | 5.136428 | 1.803490/30.4 |  |
| 17 | 166.289 | 0.7903997 | air |  |
| 18 | 36.07789 | 7.570944 | 1.455999/90.3 |  |
| 19 | -37.86468 | 0.4496936 | air |  |
| 20 | 37.05455 | 5.229943 | 1.516800/64.2 |  |
| 21 | -124.2783 | 0.3900116 | air |  |
| 22 | 83.18422 | 3.34 | 1.491000/57.562 | asphere |
| 23 | -137.8496 | 5.03 | air | asphere |
| 24 | infinity | 26 | 1.516800/64.2 |  |
| 25 | infinity | 3 | air |  |
| 26 | infinity | 2.74 | 1.471693/65.85 |  |
| 27 | infinity | 1.546789 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 32.79982 | 3.5020967E-05 | -8.659474E-08 | 1.2542213E-10 | -6.6214841E-14 | -1.0583201E-17 | 2.1834647E-20 |
| 2 | -3.143952 | 3.8128909E-05 | -1.3036009E-07 | 2.3490044E-10 | -1.595244E-13 | -2.3343029E-18 | 3.3386459E-20 |
| 22 | -96.65446 | 1.8810461E-06 | -1.372124E-07 | -1.4116834E-10 | 2.6262719E-12 | -9.9308871E-15 | 1.4447615E-17 |
| 23 | -2.165457 | 3.4512883E-06 | -3.2416442E-08 | -4.9537585E-10 | 3.3877491E-12 | -9.6148395E-15 | 1.1066089E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.78 | mm | 0.0471 | printed | Table 11 |
| magnification | magnification |  | -0.01328 |  | 5.31e-05 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no distance for the last space.
- Table 11 prints the back focal length as 28.39 mm. Traced for an object at infinity, from surface
  23 and without the prism and the plate, it is 28.42 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
