# Wide-angle lens, 5 elements, 3.23 mm, f/2.936

- lens: US9703077B2/embodiment-4
- source: US9703077B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.23
- f_number: 2.936
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 8 aspheric surfaces. The focal length is 3.23 mm at f/2.94,
with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.73224 | 1.824528 | 1.697638 / 53.0772 | element 1 |
| 2 | 4.4537 | 5.719102 | air |  |
| 3 | -71.2983 | 3.346018 | 1.6425 / 22.465 | element 2, asphere |
| 4 | -8.55674 | 4.819388 | air | asphere |
| 5 | infinity | 0.411043 | air | stop |
| 6 | -2.74745 | 0.406332 | 1.6425 / 22.465 | element 3, asphere |
| 7 | 68.4162 | 0.106082 | air | asphere |
| 8 | 2.84484 | 1.947973 | 1.5441 / 56.09 | element 4, asphere |
| 9 | -4.33717 | 0.307257 | air | asphere |
| 10 | 18.93412 | 0.57308 | 1.546532 / 57.5857 | element 5, asphere |
| 11 | -101.224 | 0.7 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.13 |  |
| 13 | infinity | 6.21241 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 46.693935 | 4.06362E-05 | 4.1047E-05 | -2.69447E-06 | 1.08908E-07 |
| 4 | -5.016332 | -4.00507E-04 | 2.26486E-05 | -2.13401E-06 | 7.98074E-08 |
| 6 | -14.936156 | 1.47864E-03 | 1.20235E-03 | -1.84135E-03 | 4.04775E-04 |
| 7 | 42.930859 | 1.81044E-02 | -4.626E-03 | 1.57706E-04 | 5.13214E-05 |
| 8 | -14.690642 | 4.33249E-03 | -1.48243E-03 | 1.03019E-04 | -9.62253E-06 |
| 9 | 0.037961 | -1.10035E-03 | 1.33296E-04 | 1.00135E-05 | -9.15092E-06 |
| 10 | 10.155042 | 4.34032E-04 | -1.74887E-04 | 3.18148E-05 | -1.61547E-06 |
| 11 | 1065.289019 | 2.09979E-04 | -2.87681E-04 | 5.27868E-05 | -3.16604E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22958 | mm | 0.0129 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.73618 | mm | 0.0539 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.706 | mm | 0.118 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.06938 | mm | 0.0326 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.48058 | mm | 0.0278 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 29.1419 | mm | 0.233 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 14.8249): element 2 from the printed radii, thickness
  and n=1.6425 gives 14.825, not 14.706 (0.8%), possibly index at 555 nm.
