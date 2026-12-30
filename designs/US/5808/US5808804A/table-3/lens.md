# Wide projection television lens, 71.8 mm, F/1.07, table 3

- lens: US5808804A/table-3
- source: US5808804A
- example: Table 3, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 71.7938
- f_number: 1.07
- magnification: -0.1007
- object_field_mm: 1270
- wavelength_um: 0.5461
- reading: AI

## Description

A wide and bright lens for a projection television with three cathode ray tubes. One such lens
stands in front of each tube. It is coupled to the tube by a liquid. The weak negative second lens
lifts the contrast of sagittal lines at the edge. By U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 780.942 from surface 1.
- Stop: -1.1 behind surface 7, as printed in the patent.
- Aperture: 77.94 mm diameter at the stop.
- Field: object heights up to 635.
- Image: surface 15, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.3941 | 9 | ACRYLIC | asphere |
| 2 | 466.5153 | 4.33006 | air | asphere |
| 3 | -377.8122 | 6 | STYRENE | asphere |
| 4 | 96.8284 | 0.5 | air | asphere |
| 5 | 102.5189 | 20 | BACD18 |  |
| 6 | -102.5189 | 0.5 | air |  |
| 7 | 61.3027 | 7.42 | ACRYLIC | asphere |
| 8 | 73.0248 | 11.1582 | air | asphere |
| 9 | 1239.739 | 10.6 | ACRYLIC | asphere |
| 10 | -83.0838 | 25.9246 | air | asphere |
| 11 | -47.9502 | 4 | ACRYLIC | asphere |
| 12 | -43.778 | 9 | 1.433/50 |  |
| 13 | infinity | 13 | 1.566/50 |  |
| 14 | -350 | -0.00106 | air |  |
| 15 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, BACD18 1.64129.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.6255E-06 | -4.9008E-10 | 3.3009E-14 | 5.0819E-17 | 5.479E-21 | 8.3799E-24 |
| 2 | 0 | -7.0677E-07 | 2.2103E-09 | -2.2134E-13 | 1.9732E-16 | -5.9307E-19 | 1.802E-22 |
| 3 | 0 | 1.9964E-06 | 4.9793E-10 | -2.9749E-13 | -3.7876E-16 | -2.5536E-19 | 1.5078E-22 |
| 4 | 0 | 9.7271E-07 | -1.7446E-09 | 1.1026E-13 | -8.829E-17 | 7.5451E-21 | 4.9259E-23 |
| 7 | 0 | -3.2052E-06 | 2.6523E-09 | -2.9026E-12 | -1.5554E-16 | 3.2886E-19 | 2.6018E-22 |
| 8 | 0 | -3.0346E-06 | -2.131E-10 | -4.5092E-13 | -7.7109E-16 | 2.1257E-19 | 3.394E-22 |
| 9 | 0 | -3.5824E-07 | 5.4545E-10 | 3.6603E-12 | -5.2265E-15 | 4.1407E-18 | -1.245E-21 |
| 10 | 0 | 8.7765E-07 | 3.7964E-09 | -6.071E-12 | 1.0036E-14 | -6.2761E-18 | 1.4278E-21 |
| 11 | 0 | -7.1405E-06 | 1.4096E-08 | -2.4445E-11 | 2.4265E-14 | -1.2615E-17 | 2.2349E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.7938 | mm | 0.287 | printed | table |
| magnification | magnification |  | -0.1007 |  | 0.0004028 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is -0.04 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
