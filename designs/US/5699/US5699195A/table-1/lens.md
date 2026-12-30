# Projection lens for a liquid crystal projector, 6 elements, 157 to 163.2 mm, F/6.8

- lens: US5699195A/table-1
- source: US5699195A
- example: Table 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: finite
- focal_length_mm: 157 to 163.2
- f_number: 6.8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Proxima Corporation from the patent "Projection lens arrangement and method of
using same", for a projector with a large liquid crystal display. Five lenses like those of a Tessar
throw the picture on the screen. The sixth, a flat plastic lens with an aspheric back, stands at the
display and sends its light into the others. Two spaces change with the distance of the screen, from
1.3 to 4.1 m.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | d2 | d4 |
|---|---|---|---|---|
| 1 | 1310 | 163.219 | 2.43829 | 5.56399 |
| 2 | 1500 | 162.007 | 2.08678 | 5.36378 |
| 3 | 2000 | 159.901 | 1.45648 | 4.96682 |
| 4 | 2500 | 158.693 | 1.08208 | 4.6731 |
| 5 | 3500 | 157.355 | 0.65608 | 4.34316 |
| 6 | 4000 | 156.955 | 0.52613 | 4.23455 |
| 7 | 4100 | 157 | 0.53906 | 4.18582 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38 | 6.902461 | 1.744 / 44.72 | element 1 |
| 2 | 228.6 | d2 | air |  |
| 3 | 417.45 | 2 | 1.744 / 44.72 | element 2 |
| 4 | 35.49 | d4 | air |  |
| 5 | infinity | 0.16769 | air | stop |
| 6 | 91.6 | 3.181673 | 1.7552 / 27.58 | element 3 |
| 7 | 378.06 | 1.322511 | air |  |
| 8 | -99.8 | 2.920215 | 1.7552 / 27.58 | element 4 |
| 9 | 72.58 | 15.165019 | 1.65844 / 50.88 | element 5 |
| 10 | -73.33 | 138 | air |  |
| 11 | infinity | 2 | 1.491 / 61.38 | element 6 |
| 12 | -76.33914 | 27 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.796023 | 2.91669E-08 | 1.6981E-12 | -1.97023E-17 | 2.27359E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 163.219 | mm | 0.653 | printed | Table 1 |
| f_2 | focal length | position 2 | 162.007 | mm | 0.648 | printed | Table 1 |
| f_3 | focal length | position 3 | 159.901 | mm | 0.64 | printed | Table 1 |
| f_4 | focal length | position 4 | 158.693 | mm | 0.635 | printed | Table 1 |
| f_5 | focal length | position 5 | 157.355 | mm | 0.629 | printed | Table 1 |
| f_6 | focal length | position 6 | 156.955 | mm | 0.628 | printed | Table 1 |
| f_7 | focal length | position 7 | 157 | mm | 0.628 | printed | Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions: the patent prints eight. The one for a screen at 3000 mm is left out, because its d4 is
  printed as 0.83325, the same number as its d2. About 4.5 is meant.
- Object and image: the first space d0 is the distance of the screen and the last one, 27, that of
  the display. The paraxial image lies 2.3 to 3.0 mm behind the display.
- Half field: 37 degrees is the number the text names for the angle that such a lens needs.
- The table was read by a program and compared with the text by an AI.
- The first aspheric term is printed as 0.291669E-.07, with a stray point. It is 2.91669E-08 here.
- Corrected on 2026-12-30: the Abbe number of surface 6 and 8 is 27.58, not 22.58. The patent prints
  22.58. Of 720 patents in LensAtlas with this index, 715 print an Abbe number within 0.25 of 27.58.
  The focus for blue and red light (486 and 656 nm) then differs by 0.3 % of the focal length
  instead of 2 %.
