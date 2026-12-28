# Miniature camera lens, 4 elements, 4.08 mm, f/2.75

- lens: US9753247B2/embodiment-6
- source: US9753247B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: 2.75
- half_field_deg: 28.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
image capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.08 mm at f/2.75, with a half field of 28.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.532 | 0.454 | 1.535 / 55.7 | element 1, asphere |
| 2 | 100 | 0.003 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 9.714 | 0.84 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.618 | 0.777 | air | asphere |
| 6 | 4.8 | 0.511 | 1.535 / 56.3 | element 3, asphere |
| 7 | 30.347 | 0.287 | air | asphere |
| 8 | -46.893 | 0.928 | 1.535 / 55.7 | element 4, asphere |
| 9 | 2.186 | 0.25 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.5847 | 1.5581E-01 | -1.0813E-01 | 8.1619E-02 | -3.0901E-01 | 2.384E-01 | 2.3631E-01 | -3.4262E-01 |
| 2 | -1 | -2.4072E-01 | 4.4239E-01 | -6.5021E-01 | 3.9893E-01 | 1.2284E-01 | 9.7209E-02 | -4.9082E-01 |
| 4 | -1 | -1.9147E-01 | 3.6754E-01 | -4.2812E-01 | 5.2865E-01 | -5.05E-01 | 1.5255E-01 | 2.2602E-01 |
| 5 | 1.3823 | -1.1428E-02 | 1.0234E-01 | -1.2337E-01 | 1.4744E-01 | -3.9448E-02 | 2.6958E-01 | -3.3504E-01 |
| 6 | 11.899 | -4.1887E-02 | -1.0293E-01 | 1.1516E-01 | -7.7673E-02 | 0 | 0 | 0 |
| 7 | -20 | -1.0408E-01 | 4.3243E-02 | -4.4363E-02 | 1.7864E-02 | -6.6637E-03 | -4.3023E-05 | 0 |
| 8 | -20 | -3.3494E-01 | 3.1993E-01 | -2.9675E-01 | 1.3827E-01 | -2.0344E-02 | -1.4747E-03 | 0 |
| 9 | -0.30508 | -2.7442E-01 | 2.0101E-01 | -1.0681E-01 | 3.0011E-02 | -4.1863E-03 | 2.2733E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.79 | mm | 0.0463 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.59 | mm | 0.0847 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
