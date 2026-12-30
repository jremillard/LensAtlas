# Miniature camera lens, 6 elements, 11.422 mm, f/2.4

- lens: US12313821B2/table-9
- source: US12313821B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.422
- f_number: 2.4
- half_field_deg: 23.765
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC from a patent on camera lenses that retract into a telephone. It has
6 elements and 12 aspheric surfaces. The focal length is 11.422 mm at f/2.4, with a half field of
23.765 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.765 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.286 | air |  |
| 2 | 2.69142 | 1.721 | 1.5444 / 55.82 | element 1, asphere |
| 3 | 9.78699 | 0.1 | air | asphere |
| 4 | -60.11203 | 0.35 | 1.6359 / 23.82 | element 2, asphere |
| 5 | 6.44692 | 0.731 | air | asphere |
| 6 | 10.89617 | 0.343 | 1.6501 / 21.44 | element 3, asphere |
| 7 | 7.24839 | 0.117 | air | asphere |
| 8 | 5.86785 | 0.658 | 1.6152 / 25.94 | element 4, asphere |
| 9 | 13.80671 | 0.772 | air | asphere |
| 10 | -3.74872 | 0.533 | 1.67 / 19.39 | element 5, asphere |
| 11 | -4.21732 | 0.348 | air | asphere |
| 12 | 5.78764 | 0.67 | 1.5444 / 55.82 | element 6, asphere |
| 13 | 4.62466 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 | filter |
| 15 | infinity | 4.247 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.8278E-04 | -9.8016E-04 | 9.4468E-04 | -5.6686E-04 | 2.0094E-04 | -4.3161E-05 | 5.3308E-06 | -3.3117E-07 | 6.0227E-09 |
| 3 | 0 | -2.8501E-02 | 2.602E-02 | -1.632E-02 | 7.3106E-03 | -2.2234E-03 | 4.3211E-04 | -5.0601E-05 | 3.24E-06 | -8.7879E-08 |
| 4 | 0 | -8.2781E-04 | 2.9475E-02 | -2.5384E-02 | 1.192E-02 | -3.2725E-03 | 4.8695E-04 | -2.6708E-05 | -1.5646E-06 | 1.8858E-07 |
| 5 | 0 | 2.8969E-02 | 2.3519E-02 | -4.058E-02 | 4.0149E-02 | -2.8386E-02 | 1.3836E-02 | -4.2627E-03 | 7.3742E-04 | -5.4114E-05 |
| 6 | 0 | -4.4774E-02 | 5.2474E-02 | -6.392E-02 | 4.7643E-02 | -2.5136E-02 | 9.6775E-03 | -2.5112E-03 | 3.8371E-04 | -2.5885E-05 |
| 7 | 0 | -1.1428E-01 | 1.382E-01 | -1.2966E-01 | 7.5046E-02 | -2.5992E-02 | 5.1073E-03 | -3.9489E-04 | -3.2764E-05 | 6.1583E-06 |
| 8 | 0 | -8.3372E-02 | 1.0506E-01 | -8.5607E-02 | 4.2344E-02 | -1.0748E-02 | 5.3294E-04 | 4.0886E-04 | -9.8543E-05 | 7.1627E-06 |
| 9 | 0 | -1.5014E-02 | 1.7904E-02 | -1.7576E-02 | 1.1131E-02 | -5.7054E-03 | 2.2765E-03 | -6.2336E-04 | 1.0026E-04 | -7.0051E-06 |
| 10 | 0 | 2.4161E-04 | 1.8437E-02 | -2.5934E-02 | 1.9825E-02 | -1.1533E-02 | 4.5669E-03 | -1.1473E-03 | 1.6476E-04 | -1.021E-05 |
| 11 | 0 | -3.1941E-02 | 4.5445E-02 | -3.3888E-02 | 1.6242E-02 | -5.4221E-03 | 1.192E-03 | -1.5366E-04 | 9.2898E-06 | -1.0239E-07 |
| 12 | 0 | -1.0512E-01 | 5.8852E-02 | -3.2106E-02 | 1.3364E-02 | -3.9724E-03 | 7.9513E-04 | -9.9343E-05 | 6.7732E-06 | -1.8239E-07 |
| 13 | 0 | -6.8805E-02 | 2.5103E-02 | -9.6501E-03 | 2.9611E-03 | -6.633E-04 | 1.0178E-04 | -9.9993E-06 | 5.6045E-07 | -1.3487E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.422 | mm | 0.0457 | printed | lens table of Embodiment 3 in text.md |
| f_e1 | focal length of element 1 |  | 6.282 | mm | 0.063 | printed | table 12 in text.md |
| f_e2 | focal length of element 2 |  | -9.138 | mm | 0.091 | printed | table 12 in text.md |
| f_e3 | focal length of element 3 |  | -34.586 | mm | 0.346 | printed | table 12 in text.md |
| f_e4 | focal length of element 4 |  | 16.08 | mm | 0.161 | printed | table 12 in text.md |
| f_e5 | focal length of element 5 |  | -92.607 | mm | 0.926 | printed | table 12 in text.md |
| f_e6 | focal length of element 6 |  | -53.051 | mm | 0.531 | printed | table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a row of its own. A negative distance to surface 1 means that it lies behind the
  vertex of that surface. The numbers of the surfaces here are one higher than in the table.
- The lens is given in the state for taking pictures. When it is put away, the last distance is 0.5
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
