# Wide projection lens with a long space behind it, 11.8 mm, F/3, embodiment 3

- lens: US6452728B2/embodiment-3
- source: US6452728B2
- example: Embodiment 3, table 5 in text.md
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
| 2 | 514.0728 | 0.290537 | air | asphere |
| 3 | 35.40269 | 6.328004 | 1.815500/44.54 |  |
| 4 | 17.97651 | 9.225756 | air |  |
| 5 | 732.3459 | 1.511957 | 1.565800/61 |  |
| 6 | 39.71425 | 4.475727 | air |  |
| 7 | -61.05018 | 17.00026 | 1.846660/23.83 |  |
| 8 | -88.2142 | 25.28463 | air |  |
| 9 | 31.6968 | 7.644573 | 1.806450/24.4 |  |
| 10 | -56.61138 | 1.525936 | 1.850259/32.3 |  |
| 11 | 400.5343 | 0.2472514 | air |  |
| 12 | infinity | 6.278201 | air | stop |
| 13 | -45.30546 | 7.217551 | 1.668921/45 |  |
| 14 | -29.10246 | 1.844334 | air |  |
| 15 | -22.93409 | 1.499244 | 1.806450/24.4 |  |
| 16 | 22.93409 | 5.404707 | 1.880670/41.01 |  |
| 17 | 84.79871 | 3.100244 | air |  |
| 18 | 35.30042 | 6.928448 | 1.438750/95 |  |
| 19 | -39.75226 | 0.3045151 | air |  |
| 20 | 38.59989 | 5.269955 | 1.565800/61 |  |
| 21 | -120.6387 | 0.4012553 | air |  |
| 22 | 83.18422 | 3.34 | 1.491000/57.562 | asphere |
| 23 | -137.8496 | 5.03 | air | asphere |
| 24 | infinity | 26 | 1.516800/64.2 |  |
| 25 | infinity | 3 | air |  |
| 26 | infinity | 2.74 | 1.471693/65.85 |  |
| 27 | infinity | 1.538586 | air |  |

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
- Table 11 prints the back focal length as 23.38 mm. Traced for an object at infinity, from surface
  23 and without the prism and the plate, it is 28.42 mm. 23.38 is a misprint of 28.38.
- The table was read by an AI from the text of the patent and traced before it was taken.
