# Miniature camera lens, 7 elements, 3.863 mm, f/2.15

- lens: US10416414B2/embodiment-2
- source: US10416414B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.863
- f_number: 2.15
- half_field_deg: 37.44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.863 mm at f/2.15, with a half field of
37.44 degrees.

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
- Half field: 37.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop in the patent, stop |
| 2 | 32.943 | 0.22 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 11.689 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.891 | 0.563 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | -254.83 | 0.471 | air | 4 in the patent, asphere |
| 6 | -26.246 | 0.421 | 1.6397 / 23.53 | 5 in the patent, element 3, asphere |
| 7 | 11.109 | 0.243 | air | 6 in the patent, asphere |
| 8 | -3.247 | 0.315 | 1.6397 / 23.53 | 7 in the patent, element 4, asphere |
| 9 | -3.021 | 0.251 | air | 8 in the patent, asphere |
| 10 | -2.25 | 0.689 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -0.856 | 0.035 | air | 10 in the patent, asphere |
| 12 | 6.945 | 0.368 | 1.882 / 37.22 | 11 in the patent, element 6, asphere |
| 13 | 4.815 | 0.05 | air | 12 in the patent, asphere |
| 14 | 2.312 | 0.35 | 2.0018 / 19.32 | 13 in the patent, element 7, asphere |
| 15 | 1.033 | 0.785 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.3846E-02 | 1.7753E-02 | -3.4523E-02 | -5.0166E-02 | 1.1911E-01 | -4.5646E-02 | -1.0487E-02 |
| 3 | 0 | 1.2634E-02 | -8.6416E-02 | 6.193E-02 | 8.3634E-04 | -3.706E-03 | 0 | 0 |
| 4 | -0.87599 | 3.3753E-02 | -1.2101E-01 | 8.3568E-02 | 3.5766E-02 | -9.4977E-02 | 1.1977E-02 | 2.7482E-02 |
| 5 | 0 | -5.2731E-02 | 3.4242E-02 | -1.81E-01 | 1.6121E-01 | 3.7696E-02 | -1.6901E-01 | 9.0253E-02 |
| 6 | 149.98 | -1.1568E-01 | 1.2267E-02 | -7.9378E-02 | 2.6625E-02 | 2.8281E-02 | 4.3221E-02 | -3.1675E-02 |
| 7 | 0 | -5.51E-02 | 1.0876E-02 | -3.7138E-02 | 2.2737E-03 | 5.9097E-03 | 2.2079E-03 | -4.4206E-03 |
| 8 | 6.399 | -4.2765E-02 | 2.3157E-02 | 3.2742E-02 | -1.3431E-02 | -4.6926E-03 | 1.2062E-03 | -1.3978E-04 |
| 9 | 2.1204 | -8.7003E-02 | 5.0596E-02 | -8.3029E-03 | 1.4388E-02 | 3.3742E-03 | -5.1312E-03 | 1.1382E-03 |
| 10 | -0.5381 | 2.0358E-03 | 2.7018E-02 | -8.9642E-03 | -2.0604E-03 | 1.2E-03 | -7.6233E-04 | 2.9129E-06 |
| 11 | -3.1191 | -3.2935E-02 | 2.0217E-02 | -2.4462E-03 | 1.8808E-04 | -2.7254E-04 | -6.182E-05 | 1.1709E-06 |
| 12 | 0 | -2.884E-02 | 3.6136E-03 | -9.204E-05 | -1.1382E-04 | 2.7027E-05 | -1.1461E-06 | -1.072E-07 |
| 13 | -6 | -1.3611E-02 | -2.4182E-03 | 3.6155E-04 | -1.2177E-04 | 1.3512E-05 | -1.1833E-07 | 1.1713E-07 |
| 14 | -4.1094 | -4.243E-02 | 4.2826E-03 | -4.3891E-04 | -1.5135E-05 | 9.6651E-07 | 2.2832E-07 | 1.4188E-07 |
| 15 | -6.0141 | -3.0896E-02 | 3.0221E-03 | -5.9898E-05 | -1.0876E-05 | 3.0986E-07 | -1.4676E-07 | 2.2387E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.863 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -26.849 | mm | 0.215 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.499 | mm | 0.028 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.055 | mm | 0.0964 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 43.534 | mm | 0.348 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.194 | mm | 0.0176 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -19.277 | mm | 0.154 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.142 | mm | 0.0171 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.44 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -27.1015), `f_element4` (calculated 43.9507),
  `f_element7` (calculated -2.15973): the high-dispersion element comes out about 1% stronger than
  printed, as if the patent computed it at another wavelength (about 555 nm) than the d-line index.
