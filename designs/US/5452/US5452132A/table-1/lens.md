# Projection lens for a television tube, 87.36 mm, F/1.1

- lens: US5452132A/table-1
- source: US5452132A
- example: Tables 1A, 1B and 1C, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.3638
- f_number: 1.1
- half_field_deg: 35.1173
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Samsung, from the patent "Projection lens system for rear type
projection television". It throws the picture of a bright one-color tube on a large screen. It has
only five lenses, and nearly all surfaces are aspheres. It is made for flat cabinets, so the field
is wide. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.1173 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.594 | 6.017 | 1.492 / 57.1 | asphere |
| 2 | 60.495 | 23.6477 | air | asphere |
| 3 | 62.462 | 25.54 | 1.517 / 64.2 | asphere |
| 4 | -140.833 | 4.2986 | air | asphere |
| 5 | -196.949 | 5 | 1.722 / 29.2 | asphere |
| 6 | 70.203 | 1.3936 | air | asphere |
| 7 | 65.339 | 18.72 | 1.639 / 55.5 | asphere |
| 8 | -94.176 | 46.5736 | air | asphere |
| 9 | -45.257 | 4.1 | 1.492 / 57.1 | asphere |
| 10 | -47.1 | 10.094 | 1.492 | cooling liquid, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -7.524222 | 2.02799E-06 | -2.85342E-09 | 9.3992E-13 | -1.05716E-16 | 3.76524E-21 | 6.78344E-25 | -2.91819E-28 | -1.65835E-32 | -3.45738E-35 |
| 2 | -0.786503 | -8.57887E-07 | -1.28715E-09 | 4.87108E-13 | 4.42591E-18 | -3.37628E-21 | -1.42865E-24 | -4.30969E-29 | 5.68213E-31 | -1.19891E-34 |
| 3 | -0.658142 | 8.4925E-08 | 1.38358E-10 | 1.82126E-15 | -3.84915E-17 | -6.0714E-22 | -2.10446E-24 | 5.6082E-28 | 4.69269E-31 | 5.82197E-34 |
| 4 | -0.093021 | -1.29114E-07 | -4.99466E-11 | -4.90575E-15 | 9.92677E-18 | 1.24225E-21 | 5.67155E-25 | 1.60732E-28 | 3.52458E-31 | -2.27794E-35 |
| 5 | 10.238331 | -2.8116E-07 | -1.53968E-11 | 4.47461E-14 | 3.35704E-17 | 8.89368E-20 | -4.33647E-23 | -1.37988E-28 | 3.18175E-31 | -2.47199E-33 |
| 6 | -11.092525 | 8.22777E-07 | 3.00587E-10 | 6.31957E-14 | -1.98053E-17 | -7.37706E-20 | 9.56694E-23 | 4.23034E-26 | 2.53309E-30 | -2.33626E-32 |
| 7 | -9.985179 | 5.60533E-07 | 8.7492E-11 | 5.4959E-15 | 1.45511E-17 | -6.14364E-20 | 1.11382E-23 | 2.07916E-27 | -3.77113E-30 | 2.43933E-33 |
| 8 | -0.167637 | -1.28042E-07 | 1.55867E-10 | -1.02839E-13 | -1.39444E-17 | 8.26265E-20 | -7.25999E-23 | -2.07671E-26 | 4.45427E-31 | -5.25137E-34 |
| 9 | -0.39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -0.59 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.3638 | mm | 0.26 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last distance is the cooling liquid between the last lens and the tube. The patent does not
  print its index and says that it is nearly that of the last lens, so 1.492 is used. With it the
  printed focal length comes out.
- The table ends in the liquid. The glass of the tube is not in it, so the place of the image cannot
  be compared. The object is taken at infinity, the patent prints no distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
