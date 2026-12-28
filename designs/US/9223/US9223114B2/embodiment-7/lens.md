# Miniature camera lens, 5 elements, 2.61 mm, f/2.4

- lens: US9223114B2/embodiment-7
- source: US9223114B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.61
- f_number: 2.4
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.61 mm at f/2.4, with a half field of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.707 | 0.248 | 1.571 / 50.9 | element 1, asphere |
| 2 | 2.352 | 0.048 | air | asphere |
| 3 | infinity | 0.13 | air | stop |
| 4 | 3.273 | 0.255 | 1.565 / 56 | element 2, asphere |
| 5 | 3.827 | 0.08 | air | asphere |
| 6 | 1.786 | 0.403 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.769 | 0.366 | air | asphere |
| 8 | -1.066 | 0.521 | 1.565 / 56 | element 4, asphere |
| 9 | -0.628 | 0.03 | air | asphere |
| 10 | 248.402 | 0.763 | 1.639 / 23.5 | element 5, asphere |
| 11 | 1.235 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.3248 | -7.7878E-02 | 2.0718E+00 | -1.7348E+01 | 6.3632E+01 | -1.1853E+02 | 8.5537E+01 | 0 |
| 2 | 1.5764 | -2.025E-01 | -2.1325E-01 | -3.3288E+00 | 1.4222E+01 | -3.2498E+01 | 2.8334E+01 | 0 |
| 4 | -21.795 | -2.0476E-01 | -4.6244E-01 | 4.4066E+00 | -2.273E+01 | 4.8561E+01 | -3.4926E+01 | 0 |
| 5 | -30 | -9.1685E-01 | -1.615E+00 | 2.7604E+01 | -1.4099E+02 | 3.8856E+02 | -5.3039E+02 | 2.7821E+02 |
| 6 | -26.918 | -7.4859E-01 | 6.5438E-01 | -3.7648E+00 | 1.511E+01 | -1.5643E+01 | 8.3934E-01 | -9.7461E-02 |
| 7 | 5 | -1.5093E-01 | -4.7322E-01 | 1.8728E+00 | -3.4282E+00 | 4.6492E+00 | -3.9994E+00 | 1.1896E+00 |
| 8 | -1.1847 | 6.5398E-03 | -4.8656E-01 | 2.554E+00 | -3.23E+00 | 1.4231E+00 | 2.8687E-01 | -4.6771E-01 |
| 9 | -1.1714 | 3.1766E-01 | -1.2589E+00 | 2.9398E+00 | -4.2477E+00 | 4.3324E+00 | -2.5704E+00 | 6.1751E-01 |
| 10 | 5 | -1.0289E-01 | 1.0767E-02 | -4.1496E-02 | 3.3395E-02 | -2.154E-02 | -5.2949E-04 | 1.8227E-04 |
| 11 | -12.256 | -8.658E-02 | 3.472E-02 | -1.439E-02 | 3.2901E-03 | -2.3604E-04 | -8.3973E-05 | 1.7216E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.61 | mm | 0.0104 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.57 | mm | 0.0766 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 34.33 | mm | 0.275 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.59 | mm | 0.0367 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.89 | mm | 0.0151 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.94 | mm | 0.0155 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
