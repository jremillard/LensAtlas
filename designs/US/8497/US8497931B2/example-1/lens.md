# Miniature camera lens, 4 elements, 3.96 mm

- lens: US8497931B2/example-1
- source: US8497931B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image taking optical system and
image pickup apparatus equipped with same". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.96 mm.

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
- Field: image heights up to 2.856.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.646 | 0.53 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -8.33 | 0.05 | air | asphere |
| 4 | 10.593 | 0.35 | 1.61421 / 25.6 | element 2, asphere |
| 5 | 2.267 | 0.8 | air | asphere |
| 6 | -2.257 | 0.48 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -0.833 | 0.1 | air | asphere |
| 8 | -4.983 | 0.57 | 1.53368 / 55.9 | element 4, asphere |
| 9 | 1.485 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.1 | air |  |
| 12 | infinity | 0.4 | 1.5255 / 62.5 |  |
| 13 | infinity | 0.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.029 | -4.96088E-03 | -2.12305E-02 | -4.11858E-02 | 1.63959E-02 | -2.68626E-02 | -6.01198E-02 |
| 3 | -0.776 | -3.69433E-02 | -4.04058E-02 | -3.45728E-02 | 7.9327E-02 | -2.39612E-02 | 1.36698E-02 |
| 4 | 45.876 | -2.72068E-02 | -3.89683E-02 | 3.96242E-02 | 8.18005E-02 | 1.43759E-01 | -1.77875E-01 |
| 5 | -1.376 | 5.47671E-02 | 7.01884E-03 | -3.51228E-02 | 1.65287E-01 | 1.55254E-02 | -4.13544E-01 |
| 6 | 1.042 | -8.36153E-02 | 1.1075E-02 | -1.3744E-02 | 4.58138E-03 | 3.16333E-02 | -6.39653E-02 |
| 7 | -3.283 | -1.64893E-01 | 7.81761E-02 | -5.64912E-03 | 9.85034E-03 | -2.35082E-03 | -1.67209E-03 |
| 8 | -1.128 | -5.66426E-03 | -1.29375E-02 | 8.54575E-03 | -1.74327E-03 | 2.73684E-04 | -4.14068E-05 |
| 9 | -13.339 | -7.78939E-02 | 2.26253E-02 | -7.59608E-03 | 1.54265E-03 | -2.34215E-04 | 1.84758E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.76 | mm | 0.00704 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
