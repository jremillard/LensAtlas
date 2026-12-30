# Phone camera lens, 2 elements, 3.4 mm, f/2.8

- lens: US6836376B2/example-3
- source: US6836376B2
- example: third example, FIG. 5
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2.8
- half_field_deg: 33.15
- wavelength_um: 0.5461
- reading: AI

## Description

A very small lens of two plastic elements for the camera of a mobile phone, with the stop in front
and a cover glass over the sensor. From the patent "Imaging lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 16.926 | 2.7 | 1.52692 / 56.2 | element 1, asphere |
| 3 | -0.897 | 0.05 | air | asphere |
| 4 | 5.129 | 0.78 | 1.58961 / 30 | element 2, asphere |
| 5 | 0.855 | 0.75 | air | asphere |
| 6 | infinity | 0.3 | 1.51825 / 64.2 | cover glass |
| 7 | infinity | 1.012 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -4.218759E-02 | -2.052235E-02 |
| 3 | -2.884383 | -5.838604E-02 | 1.432816E-03 |
| 4 | 7.457915 | -4.9162E-02 | 2.133099E-03 |
| 5 | -4.045224 | -3.85167E-03 | 3.233996E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | line above the table |
| f_element1 | focal length of element 1 | surfaces 2 and 3 alone | 1.71 | mm | 0.00684 | printed | line above the table |
| f_element2 | focal length of element 2 | surfaces 4 and 5 alone | -1.87 | mm | 0.00748 | printed | line above the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the term B of surface 3 of the patent (surface 4 here) is printed as
  2.133099E-2. With it the picture is unsharp by 0.3 to 0.7 mm at the edge of the field, with
  2.133099E-3 by less than 0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
