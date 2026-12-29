# Camera lens, 7 elements, 4.86 mm

- lens: US9507127B2/example-21
- source: US9507127B2
- example: Example 21, TABLE-US-00021 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.86
- f_number: 1.5
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.86 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.0107 | 0.9 | 1.5891 / 61.1 | element 1 |
| 2 | 3.892 | 2.8 | air |  |
| 3 | -32.8917 | 3.4999 | 1.9037 / 31.3 | element 2 |
| 4 | -11.2358 | 0.2498 | air |  |
| 5 | 15.2373 | 2.229 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -16.4751 | 0.2 | air | asphere |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -6.2629 | 1 | 1.6335 / 23.6 | element 4, asphere |
| 9 | -431.2715 | 0.6 | air | asphere |
| 10 | -102.6868 | 3 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -6.6037 | 0.1072 | air | asphere |
| 12 | 5.9824 | 4.0121 | 1.5891 / 61.1 | element 6 |
| 13 | -8.4581 | 0.88 | air |  |
| 14 | -5.116 | 0.8502 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.76234 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0.2672988 | -6.764982E-04 | 9.6416835E-06 | -1.5034334E-06 | -3.6148733E-08 | 3.2472497E-09 | 1.4028342E-09 | 6.9875212E-10 |
| 6 | 0.2186121 | -8.0092355E-04 | -5.8735782E-05 | -1.1678E-06 | 4.462708E-07 | 9.5652273E-08 | 8.9804507E-09 | -1.6412884E-09 |
| 8 | -0.987148849 | 5.5508345E-03 | -3.8122718E-04 | 7.7695744E-06 | 1.3694439E-06 | 9.6194622E-08 | -2.2187321E-08 | -1.0497061E-09 |
| 9 | -1 | 7.0289821E-03 | 1.5128722E-04 | 3.4177173E-06 | 3.1171762E-07 | -2.6082829E-08 | -8.9759922E-09 | 2.1451224E-10 |
| 10 | 0 | 1.4221628E-03 | 3.5285424E-04 | -1.6804859E-05 | -1.3972364E-07 | -2.4849003E-08 | 9.6555535E-10 | -3.9158072E-11 |
| 11 | -1.0034068488 | -7.3940192E-04 | -3.6352714E-05 | -1.6672164E-06 | -3.9149578E-08 | -2.5404292E-09 | -9.6970634E-10 | -4.5347606E-11 |
| 14 | -3.1678823 | -4.488557E-03 | 2.221718E-05 | -9.178371E-07 | -3.7215715E-07 | 5.893302E-08 | 1.9727222E-08 | -2.6977002E-09 |

| surface | A10 | A11 |
|---|---|---|
| 5 | -5.1173661E-11 | -2.7739474E-13 |
| 6 | -7.2878212E-11 | 9.8847742E-12 |
| 8 | 4.7564489E-10 | -4.280558E-11 |
| 9 | -1.8478447E-11 | -8.1016139E-12 |
| 10 | 7.7652402E-11 | -2.5034022E-12 |
| 11 | -1.6956749E-12 | 1.3123297E-12 |
| 14 | 5.6360004E-11 | 4.2317947E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.86 | mm | 0.0194 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
