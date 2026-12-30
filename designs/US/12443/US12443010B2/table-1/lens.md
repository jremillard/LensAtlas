# Wide-angle lens, 7 elements, 1.517 mm

- lens: US12443010B2/table-1
- source: US12443010B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.517
- half_field_deg: 98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens assembly
and imaging device including seven lenses of −−−++−+ or −−−+−++ refractive powers". It has 7
elements and 7 aspheric surfaces. The focal length is 1.517 mm, with a half field of 98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 98 degrees.
- Image: surface 19, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.2000 | 1 | 1.77 / 49.61 | element 1 |
| 2 | 3.8000 | 2.92 | air |  |
| 3 | 19.3000 | 0.5 | 1.77 / 49.61 | element 2 |
| 4 | 2.4000 | 1.3 | air |  |
| 5 | -25.9000 | 0.85 | 1.54 / 56.00 | element 3, asphere |
| 6 | 4.5000 | 0.4 | air | asphere |
| 7 | 4.7000 | 2.4 | 1.92 / 20.88 | element 4 |
| 8 | -23.4000 | 0.244 | air |  |
| 9 | infinity | 0.174 | air | stop |
| 10 | 4.4000 | 2.1 | 1.54 / 56.00 | element 5, asphere |
| 11 | -1.8000 | 0.58 | 1.64 / 23.53 | element 6, asphere |
| 12 | 10.0000 | 0.558 | air | asphere |
| 13 | 3.3000 | 2.5 | 1.59 / 61.16 | element 7, asphere |
| 14 | -4.7000 | 0.1 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.21 | filter or cover glass |
| 18 | infinity | 2.255473 | air |  |
| 19 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -7.7679E-03 | 5.7406E-04 | 1.0166E-04 | 4.9333E-06 | -3.3705E-07 |
| 6 | -5.2609 | -2.2839E-04 | -2.3626E-03 | 1.7896E-03 | -4.3271E-04 | 8.712E-05 |
| 10 | 0 | 1.7843E-03 | -3.6582E-03 | 4.7222E-03 | -1.9787E-03 | 1.554E-04 |
| 11 | 0 | -6.9696E-02 | 2.7876E-02 | -1.5212E-02 | 5.4528E-03 | -1.7209E-03 |
| 12 | 0 | -3.0812E-02 | 1.073E-02 | -2.7698E-03 | 5.193E-04 | -2.0319E-05 |
| 13 | -6.8067 | -4.4136E-03 | 7.7472E-04 | -3.8967E-04 | 7.9255E-05 | -8.9638E-06 |
| 14 | 0 | 2.0513E-03 | -1.7451E-04 | -3.3349E-05 | 2.0447E-06 | 3.5016E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.517 | mm | 0.0264 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 2.2 for the last distance. There the rays do not meet: they come together 2.2668
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.542 mm) can differ a little from the printed one.
