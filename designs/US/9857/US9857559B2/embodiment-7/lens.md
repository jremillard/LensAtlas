# Miniature camera lens, 6 elements, 7.34 mm, f/2.65

- lens: US9857559B2/embodiment-7
- source: US9857559B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.34
- f_number: 2.65
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 7.34 mm at f/2.65, with a half field of 18.5 degrees.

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
- Half field: 18.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.894 | 0.872 | 1.535 / 56.3 | element 1, asphere |
| 2 | -11.754 | 0.03 | air | asphere |
| 3 | infinity | 0.024 | air | stop |
| 4 | -77.548 | 0.23 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.487 | 0.317 | air | asphere |
| 6 | 5.5 | 0.34 | 1.535 / 56.3 | element 3, asphere |
| 7 | 4.597 | 0.241 | air | asphere |
| 8 | 11.705 | 0.468 | 1.608 / 25.7 | element 4, asphere |
| 9 | -8.638 | 0.179 | air | asphere |
| 10 | 1.714 | 0.23 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.259 | 2.748 | air | asphere |
| 12 | -2.638 | 0.304 | 1.535 / 56.3 | element 6, asphere |
| 13 | -4.037 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.13548 | -1.3365E-03 | -7.3293E-03 | 1.1371E-02 | -1.1736E-02 | 6.1517E-03 | -1.5286E-03 |
| 2 | -1 | -1.5478E-02 | 5.0418E-02 | -9.7175E-03 | -2.2992E-02 | 1.5264E-02 | -2.9579E-03 |
| 4 | -50 | -6.7159E-02 | 1.2146E-01 | -6.3978E-02 | -1.8916E-03 | 1.3861E-02 | -3.2776E-03 |
| 5 | -4.783 | -7.5782E-03 | 7.477E-02 | -4.2395E-02 | 1.177E-02 | 3.9561E-03 | 7.136E-04 |
| 6 | -1 | -4.367E-02 | 2.9576E-02 | -2.9239E-03 | 5.8726E-03 | -1.3121E-03 | -5.4848E-04 |
| 7 | -14.447 | -4.3815E-02 | -1.9454E-02 | 2.354E-02 | 2.34E-03 | -6.7124E-03 | -5.8719E-04 |
| 8 | -34.725 | 6.9614E-02 | -1.3617E-01 | 8.6542E-02 | -4.7114E-02 | 1.813E-02 | -4.6189E-03 |
| 9 | 20 | 5.5E-02 | -9.3344E-02 | 2.5083E-02 | -2.5731E-03 | 2.8081E-03 | -1.3237E-03 |
| 10 | -5.0891 | -2.3314E-01 | 3.0438E-02 | 4.7505E-04 | -1.3566E-03 | 9.2896E-03 | -4.6847E-03 |
| 11 | -3.9429 | -1.6325E-01 | 5.0934E-02 | 1.4832E-02 | -7.2769E-03 | -8.1351E-04 | 4.9716E-04 |
| 12 | -5.6805 | -5.1096E-02 | 1.1568E-02 | -2.2538E-03 | 2.8861E-05 | 1.3986E-04 | -1.6635E-05 |
| 13 | -3.3676 | -3.5467E-02 | 5.9971E-03 | -1.7044E-03 | 3.7451E-04 | -4.8938E-05 | 5.0114E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.34 | mm | 0.0294 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.92 | mm | 0.0314 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -60.34 | mm | 0.483 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.25 | mm | 0.066 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.62 | mm | 0.085 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.4 | mm | 0.123 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
