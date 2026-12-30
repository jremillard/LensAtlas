# Wide projection lens with a long space behind it, 11.8 mm, F/3, embodiment 5

- lens: US6452728B2/embodiment-5
- source: US6452728B2
- example: Embodiment 5, table 9 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.77
- f_number: 3.0
- half_field_deg: 40.8
- magnification: -0.013263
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
| 1 | -523.6556 | 4 | 1.491000/57.5624 | asphere |
| 2 | 514.0728 | 0.2507191 | air | asphere |
| 3 | 31.79713 | 5.83051 | 1.815500/44.54 |  |
| 4 | 17.41408 | 8.94829 | air |  |
| 5 | 250.0999 | 1.500401 | 1.518206/65 |  |
| 6 | 32.69828 | 5.044313 | air |  |
| 7 | -50.54402 | 17.00136 | 1.808095/22.8 |  |
| 8 | -116.8878 | 28.05658 | air |  |
| 9 | 27.78104 | 2.077707 | 1.784700/26.1 |  |
| 10 | -379.0815 | 1.499639 | 1.822230/37.45 |  |
| 11 | 192.1694 | 1.933463 | air |  |
| 12 | infinity | 13.95595 | air | stop |
| 13 | -33.44034 | 1.499981 | 1.670030/47.11 |  |
| 14 | -17.82397 | 0.4832298 | air |  |
| 15 | -15.78343 | 1.498544 | 1.806450/24.4 |  |
| 16 | 15.78343 | 5.389283 | 1.784723/25.7 |  |
| 17 | 188.8437 | 0.2447158 | air |  |
| 18 | 35.68195 | 6.9571 | 1.455999/90.3 |  |
| 19 | -31.56879 | 3.626223 | air |  |
| 20 | 33.3398 | 5.424156 | 1.518350/60.3 |  |
| 21 | -157.8581 | 0.5667947 | air |  |
| 22 | 83.18422 | 3.34 | 1.491000/57.5624 | asphere |
| 23 | -137.8496 | 5.03 | air | asphere |
| 24 | infinity | 26 | 1.516800/64.2 |  |
| 25 | infinity | 3 | air |  |
| 26 | infinity | 2.74 | 1.471693/65.8495 |  |
| 27 | infinity | 1.538908 | air |  |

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
| f | focal length |  | 11.77 | mm | 0.0471 | printed | Table 11 |
| magnification | magnification |  | -0.013263 |  | 5.31e-05 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no distance for the last space.
- Table 11 prints the back focal length as 28.39 mm. Traced for an object at infinity, from surface
  23 and without the prism and the plate, it is 28.42 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
