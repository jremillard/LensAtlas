# Miniature camera lens, 4 elements, 3.689 mm, f/2.44

- lens: US8520321B2/example-1
- source: US8520321B2
- example: Working Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.689
- f_number: 2.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.689 mm at f/2.44.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 2.00231 | 0.835 | 1.535 / 56.3 | 1 in the patent, element 1, asphere |
| 3 | -3.79955 | 0.046 | air | 2 in the patent, asphere |
| 4 | -14.6265 | 0.399 | 1.614 / 25.6 | 3 in the patent, element 2, asphere |
| 5 | 2.93532 | 0.605 | air | 4 in the patent, asphere |
| 6 | -4.74116 | 0.745 | 1.535 / 56.3 | 5 in the patent, element 3, asphere |
| 7 | -1.07515 | 0.229 | air | 6 in the patent, asphere |
| 8 | 7.36567 | 0.516 | 1.535 / 56.3 | 7 in the patent, element 4, asphere |
| 9 | 1.02437 | 0.265 | air | 8 in the patent, asphere |
| 10 | infinity | 0.1 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.869 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.336685 | 0 | -2.0807E-02 | 0 | -3.9541E-02 | 0 | 4.4012E-02 | 0 |
| 3 | 0.23868 | 0 | -1.7483E-02 | 0 | 1.885E-02 | 0 | 3.8566E-02 | 0 |
| 4 | -5.28891 | 3.967E-03 | -2.3964E-02 | -1.48E-04 | 1.8016E-02 | 4.4661E-02 | 7.0358E-02 | -5.8581E-02 |
| 5 | -0.825023 | 9.661E-03 | -1.9778E-02 | 5.4322E-02 | -2.5593E-02 | -3.3443E-02 | 4.6107E-02 | 3.4257E-02 |
| 6 | 0.971101 | 5.741E-03 | 6.5361E-02 | -6.7718E-02 | 1.3474E-02 | 8.226E-03 | -6.12E-04 | 2.215E-03 |
| 7 | -3.66468 | -3.088E-03 | -6.235E-02 | 8.7861E-02 | -1.20656E-01 | 6.9525E-02 | -1.659E-03 | 1.2321E-02 |
| 8 | -10 | -3.1081E-02 | -1.63997E-01 | 7.0842E-02 | -1.2504E-02 | 1.5874E-02 | 4.29E-04 | -5.028E-03 |
| 9 | -6.36825 | 5.7652E-02 | -2.37382E-01 | 1.68737E-01 | -4.1728E-02 | -1.0708E-02 | 8.474E-03 | -1.662E-03 |

| surface | A10 | A12 | A16 | A18 |
|---|---|---|---|---|
| 2 | -5.8759E-02 | 1.8339E-02 | 0 | 0 |
| 3 | -6.3591E-02 | 1.1704E-02 | 9.588E-03 | -9.119E-03 |
| 4 | -1.6542E-02 | 0 | 0 | 0 |
| 5 | -2.6803E-02 | 0 | 0 | 0 |
| 6 | -4.574E-03 | 0 | 0 | 0 |
| 7 | -9.63E-03 | 0 | 0 | 0 |
| 8 | 1.165E-03 | 0 | 0 | 0 |
| 9 | 6.7E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.689 | mm | 0.0148 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.582 | mm | 0.0207 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.946 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.429 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.921 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
