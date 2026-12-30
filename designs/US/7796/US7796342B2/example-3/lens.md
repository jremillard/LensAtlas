# Capsule endoscope objective, 5 elements, 1 mm, f/1.4

- lens: US7796342B2/example-3
- source: US7796342B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 84.1
- wavelength_um: 0.5876
- reading: AI

## Description

A capsule endoscope objective by Fujifilm Corporation from the patent "Imaging lens system and
capsule endoscope". It has 5 elements and six aspheric surfaces. The focal length is 1 mm at f/1.4,
with a half field of 84.1 degrees. It looks through the front cover of a capsule that is swallowed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 24.3625 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 84.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.0255 | 1.9297 | 1.575 / 32.2 | front cover |
| 2 | 11.0958 | 9.8032 | air |  |
| 3 | 4.5962 | 1.2061 | 1.53039 / 55.2 | element 1, asphere |
| 4 | 0.7626 | 1.8407 | air | asphere |
| 5 | infinity | 0.6628 | air | stop |
| 6 | 29.9508 | 1.9689 | 1.53039 / 55.2 | element 2, asphere |
| 7 | -2.0294 | 0.2413 | air | asphere |
| 8 | -29.3124 | 0.7236 | 1.92286 / 18.9 | element 3 |
| 9 | 4.8243 | 3.7077 | 1.72916 / 54.7 | element 4 |
| 10 | -5.0041 | 0.2412 | air |  |
| 11 | 4.2899 | 2.412 | 1.53039 / 55.2 | element 5, asphere |
| 12 | -2.6662 | 0.4646 | air | asphere |
| 13 | infinity | 1.3146 | 1.5592 / 53.9 | cover glass |
| 14 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | -3.1911E-02 | -1.3237E-02 | 2.6667E-03 | 1.009E-03 | 1.6604E-04 | -4.8482E-06 | -1.4417E-05 | -5.8184E-06 | -1.5724E-06 | -1.6519E-07 | 7.8017E-08 | 5.7448E-08 | 1.9743E-08 | 1.3443E-09 | -2.2787E-09 | -4.9358E-10 | 1.4347E-10 | 1.6018E-13 |
| 4 | -1 | -7.2213E-01 | 1.0601E+00 | -3.2718E-01 | -4.1593E-01 | -3.5206E-02 | 2.3279E-01 | 1.6234E-01 | -5.0788E-02 | -1.4257E-01 | 5.1202E-02 | 1.3674E-02 | -5.557E-03 | -5.0334E-05 | 1.6869E-17 | 6.9935E-19 | -9.2841E-17 | -5.1143E-16 | -2.1203E-17 |
| 6 | -1 | 6.5178E-03 | -6.7047E-05 | -5.3129E-02 | 6.9474E-03 | 3.5489E-02 | -8.0267E-05 | -1.2559E-02 | -8.5493E-03 | 5.9519E-04 | 1.6546E-02 | -1.0997E-02 | 1.7577E-03 | 1.2639E-04 | -1.432E-07 | 4.9356E-09 | 3.4281E-17 | 9.1722E-19 | 3.8025E-20 |
| 7 | -1 | -3.8364E-03 | 1.5483E-02 | -1.0465E-02 | 1.2919E-03 | -7.6095E-03 | 2.6037E-03 | 1.1487E-03 | 8.7078E-04 | 2.402E-05 | -8.3396E-04 | -1.2885E-04 | 2.942E-04 | -2.4577E-05 | -1.2654E-05 | -1.4738E-07 | 4.9787E-10 | 1.202E-21 | 5.8918E-20 |
| 11 | -1 | -3.5805E-02 | 4.6875E-02 | -1.4934E-02 | -8.0459E-04 | 7.4194E-04 | 1.406E-04 | -9.2904E-06 | -9.8806E-06 | -3.2675E-06 | -7.1004E-07 | -3.9997E-08 | 3.3395E-08 | 2.5653E-08 | 1.1006E-08 | 3.1808E-09 | -4.5905E-10 | -3.1571E-10 | -1.5121E-11 |
| 12 | -1 | 7.1495E-02 | 1.7164E-03 | -8.3989E-04 | -1.0037E-03 | -4.0258E-04 | -9.5516E-05 | 1.9474E-05 | 3.7285E-05 | 6.2802E-07 | 3.3755E-07 | -1.8678E-07 | -1.3249E-07 | -4.0694E-08 | -8.1148E-09 | 1.3025E-09 | 2.9595E-09 | -1.6047E-10 | -9.2263E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 5 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 24.3625 mm | 0 | mm | 0.15 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the object as surface 1. It is a sphere with the radius 37.388 mm. So surface 1
  here is surface 2 of the patent, and so on.
- The aspheric surfaces have odd terms too.
- The numbers are scaled to a focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
