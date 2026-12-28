# Miniature camera lens, 6 elements, 4.213 mm, f/1.69

- lens: US10935769B2/embodiment-3
- source: US10935769B2
- example: Embodiment 3, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.213
- f_number: 1.69
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.213 mm at f/1.69, with a half field
of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.4995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.541 | air | stop in the patent, stop |
| 2 | 1.6226 | 0.71 | 1.5173 / 95 | 1 in the patent, element 1, asphere |
| 3 | 3.6766 | 0.195 | air | 2 in the patent, asphere |
| 4 | 4.1274 | 0.235 | 1.683 / 17.5 | 3 in the patent, element 2, asphere |
| 5 | 3.7343 | 0.316 | air | 4 in the patent, asphere |
| 6 | 11.4371 | 0.33 | 1.544 / 56.04 | 5 in the patent, element 3, asphere |
| 7 | 40.153 | 0.3 | air | 6 in the patent, asphere |
| 8 | 5.7771 | 0.269 | 1.615 / 25.96 | 7 in the patent, element 4, asphere |
| 9 | 2.8778 | 0.256 | air | 8 in the patent, asphere |
| 10 | 4.2636 | 0.649 | 1.544 / 56.04 | 9 in the patent, element 5, asphere |
| 11 | -2.2387 | 0.443 | air | 10 in the patent, asphere |
| 12 | -2.9794 | 0.345 | 1.535 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 2.4203 | 0.3 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.485 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.35258 | -5.4862E-03 | 1.0196E-01 | -3.8343E-01 | 8.9351E-01 | -1.2898E+00 | 1.1647E+00 | -6.4014E-01 |
| 3 | 8.242 | -5.0434E-02 | 7.1227E-02 | -5.0285E-01 | 1.7549E+00 | -3.6541E+00 | 4.5965E+00 | -3.4441E+00 |
| 4 | 11.783 | -9.3334E-02 | 9.6001E-02 | -4.8002E-01 | 1.6571E+00 | -3.4297E+00 | 4.4179E+00 | -3.4753E+00 |
| 5 | 6.8479 | -5.8993E-02 | -6.2674E-02 | 6.1839E-01 | -2.4847E+00 | 6.2679E+00 | -9.7231E+00 | 9.0648E+00 |
| 6 | -91.109 | -5.6318E-02 | -7.016E-02 | 4.2569E-01 | -2.0639E+00 | 5.5127E+00 | -8.9035E+00 | 8.5979E+00 |
| 7 | -25.604 | -5.7045E-02 | -2.296E-01 | 1.1412E+00 | -3.2811E+00 | 5.6631E+00 | -6.1987E+00 | 4.2183E+00 |
| 8 | 14.965 | -2.7961E-01 | 1.2308E-01 | 1.3321E-01 | -3.9316E-01 | 3.9967E-01 | -2.299E-01 | 8.0476E-02 |
| 9 | -23.147 | -1.7459E-01 | -3.8145E-02 | 2.9425E-01 | -4.4351E-01 | 3.7139E-01 | -1.864E-01 | 5.5867E-02 |
| 10 | -11.385 | 3.0275E-02 | -1.3211E-01 | 1.7735E-01 | -1.5263E-01 | 8.5152E-02 | -3.0834E-02 | 6.8666E-03 |
| 11 | -9.2618 | 4.0425E-02 | -2.2813E-02 | 4.5557E-03 | 1.0294E-02 | -9.8841E-03 | 3.8399E-03 | -7.6903E-04 |
| 12 | -0.79298 | -1.3321E-01 | 6.9788E-02 | -3.7922E-02 | 2.6379E-02 | -1.1035E-02 | 2.5694E-03 | -3.3714E-04 |
| 13 | -17.941 | -9.6907E-02 | 4.6846E-02 | -1.803E-02 | 4.737E-03 | -7.5961E-04 | 5.3508E-05 | 1.7246E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.9568E-01 | -2.5565E-02 |
| 3 | 1.4153E+00 | -2.4638E-01 |
| 4 | 1.5307E+00 | -2.9059E-01 |
| 5 | -4.6618E+00 | 1.0209E+00 |
| 6 | -4.5782E+00 | 1.0349E+00 |
| 7 | -1.633E+00 | 2.7573E-01 |
| 8 | -1.7246E-02 | 1.9459E-03 |
| 9 | -9.2526E-03 | 6.522E-04 |
| 10 | -8.4041E-04 | 4.2901E-05 |
| 11 | 7.8299E-05 | -3.2026E-06 |
| 12 | 2.3505E-05 | -6.7995E-07 |
| 13 | -4.6346E-07 | 1.8252E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.213 | mm | 0.0169 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.012 | mm | 0.0401 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -75.179 | mm | 0.601 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 29.178 | mm | 0.233 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.601 | mm | 0.0768 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.787 | mm | 0.0223 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.434 | mm | 0.0195 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.4995 deg | 3.552 | mm | 0.071 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, number of surfaces.
- **Doubtful value** `f_element2` (calculated -75.7949): printed -75.179, table gives -75.79; weak
  element, sensitive to rounding.
