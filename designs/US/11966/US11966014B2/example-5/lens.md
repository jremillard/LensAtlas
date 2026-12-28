# Miniature camera lens, 7 elements, 4.1 mm, f/1.64

- lens: US11966014B2/example-5
- source: US11966014B2
- example: Example 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 1.64
- half_field_deg: 40.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 4.1 mm at f/1.64, with a
half field of 40.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7986 | 0.4883 | 1.54 / 55.9 | element 1, asphere |
| 2 | -35.8767 | 0.1088 | air | asphere |
| 3 | 9.3621 | 0.2328 | 1.55 / 56.1 | element 2, asphere |
| 4 | 7.9098 | 0.1 | air | asphere |
| 5 | -100 | 0.2211 | 1.67 / 20.4 | element 3, asphere |
| 6 | -39.7862 | 0.3395 | air | asphere |
| 7 | infinity | 0.2685 | air | stop in the patent, stop |
| 8 | -16.7623 | 0.4705 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -9.3607 | 0.1149 | air | 8 in the patent, asphere |
| 10 | 99 | 0.836 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 4.5581 | 0.1776 | air | 10 in the patent, asphere |
| 12 | 2.3777 | 0.7726 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -24.2483 | 0.8292 | air | 12 in the patent, asphere |
| 14 | 45.9234 | 0.22 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 1.6999 | 0.1702 | air | 14 in the patent, asphere |
| 16 | infinity | 0.2 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.1 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.9484 | 1.1392E-02 | -1.36E-03 | -5.509E-02 | 1.218E-01 | -1.6178E-01 | 1.2985E-01 | -6.119E-02 |
| 2 | -80 | -4.66E-03 | 1.6213E-02 | 5.33E-04 | -6.357E-02 | 1.0683E-01 | -8.535E-02 | 3.6205E-02 |
| 3 | 18.2817 | -2.576E-02 | 1.7199E-01 | -4.5081E-01 | 9.3499E-01 | -1.3999E+00 | 1.3901E+00 | -8.496E-01 |
| 4 | 5.2123 | -1.2545E-01 | 1.063E-01 | -4.81E-02 | -1.6282E-01 | 3.8069E-01 | -3.4111E-01 | 1.4129E-01 |
| 5 | 0 | -9.356E-02 | 8.2776E-02 | 3.9158E-02 | -2.9618E-01 | 5.8681E-01 | -6.0882E-01 | 3.4607E-01 |
| 6 | 37.1745 | -1.568E-02 | 8.198E-03 | 1.6847E-01 | -4.6353E-01 | 7.0269E-01 | -6.5959E-01 | 3.7189E-01 |
| 8 | 0 | -2.654E-02 | -3.8E-05 | -3.685E-02 | 9.6477E-02 | -1.2741E-01 | 9.0014E-02 | -3.283E-02 |
| 9 | 9.8505 | -3.507E-02 | -9.142E-02 | 1.9614E-01 | -3.4068E-01 | 4.089E-01 | -3.2211E-01 | 1.5671E-01 |
| 10 | 0 | -3.787E-02 | -6.196E-02 | 1.2117E-01 | -1.7187E-01 | 1.4181E-01 | -6.123E-02 | 5.665E-03 |
| 11 | -27.9167 | -6.583E-02 | 3.8776E-02 | -1.733E-02 | 1.39E-04 | 4.506E-03 | -2.77E-03 | 8.36E-04 |
| 12 | -1.5157 | -8.504E-02 | 4.4186E-02 | -1.722E-02 | 3.238E-03 | 2.12E-04 | -2.5E-04 | 4.31E-05 |
| 13 | -80 | 1.1473E-02 | -2.715E-02 | 2.6426E-02 | -1.685E-02 | 6.735E-03 | -1.67E-03 | 2.47E-04 |
| 14 | 72.329 | -3.5346E-01 | 2.4514E-01 | -1.0881E-01 | 3.0447E-02 | -5.15E-03 | 5.04E-04 | -2.5E-05 |
| 15 | -10.1075 | -1.1317E-01 | 7.2299E-02 | -2.793E-02 | 7.024E-03 | -1.18E-03 | 1.32E-04 | -9.5E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.5431E-02 | -1.59E-03 |
| 2 | -7.82E-03 | 6.78E-04 |
| 3 | 2.8537E-01 | -3.999E-02 |
| 4 | -2.268E-02 | 2.34E-04 |
| 5 | -1.0129E-01 | 1.1913E-02 |
| 6 | -1.1499E-01 | 1.5076E-02 |
| 8 | 4.659E-03 | 1.2E-04 |
| 9 | -4.253E-02 | 4.903E-03 |
| 10 | 5.075E-03 | -1.42E-03 |
| 11 | -1.3E-04 | 8.28E-06 |
| 12 | -1.9E-06 | -6.7E-08 |
| 13 | -2E-05 | 6.63E-07 |
| 14 | 4.03E-07 | 8.08E-09 |
| 15 | 3.88E-07 | -6.9E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.86 | mm | 0.0389 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -99 | mm | 0.792 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 99.11 | mm | 0.793 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 37.98 | mm | 0.304 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.2 | mm | 0.0576 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.01 | mm | 0.0321 | printed | TABLE-US-00013 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.45 deg | 3.54 | mm | 0.0708 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
