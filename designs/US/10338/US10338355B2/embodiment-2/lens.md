# Infrared lens, 4 elements, 5.29 mm, f/2.2

- lens: US10338355B2/embodiment-2
- source: US10338355B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.29
- f_number: 2.2
- half_field_deg: 32
- wavelength_um: 0.83
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens assembly". It has 4 elements
and 8 aspheric surfaces. The focal length is 5.29 mm at f/2.2, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.83 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.868 | 0.814 | 1.569 / 30.2 | element 1, asphere |
| 2 | 4.693 | 0.201 | air | asphere |
| 3 | infinity | 0.718 | air | stop |
| 4 | -4.198 | 0.45 | 1.638 / 20.4 | element 2, asphere |
| 5 | -5.175 | 0.292 | air | asphere |
| 6 | -2.053 | 0.858 | 1.638 / 20.4 | element 3, asphere |
| 7 | -1.299 | 0.719 | air | asphere |
| 8 | -2.761 | 0.445 | 1.528 / 55.8 | element 4, asphere |
| 9 | 6.719 | 0.7 | air | asphere |
| 10 | infinity | 0.4 | 1.51 / 64.2 |  |
| 11 | infinity | 0.659 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.73891 | 1.6899E-02 | 2.7046E-03 | 1.0578E-03 | -1.5051E-03 | 1.9541E-03 | -8.788E-04 | 0 |
| 2 | -72.087 | 8.105E-02 | -9.8188E-02 | 8.9977E-02 | -5.4113E-02 | 1.2343E-02 | 0 | 0 |
| 4 | 10.334 | -8.6527E-02 | 3.3786E-02 | -1.0893E-01 | 1.3072E-01 | -4.519E-02 | 0 | 0 |
| 5 | -2.6464 | -8.1472E-02 | 2.0949E-02 | 1.6227E-02 | -4.3577E-02 | 4.2891E-02 | -1.1321E-02 | 0 |
| 6 | 0.18525 | -1.6127E-02 | 6.4768E-02 | -5.9831E-03 | -3.4749E-02 | 2.4229E-02 | -4.6441E-03 | 0 |
| 7 | -4.1809 | -1.1507E-01 | 1.2222E-01 | -7.4934E-02 | 3.4251E-02 | -1.1976E-02 | 2.5363E-03 | -2.258E-04 |
| 8 | -4.0568 | 1.3016E-01 | -7.1639E-02 | 2.2199E-02 | -4.1194E-03 | 4.0622E-04 | -1.5952E-05 | 0 |
| 9 | 4.4934 | 1.5359E-02 | -1.6427E-02 | 4.4071E-03 | -6.6584E-04 | 5.1909E-05 | -1.9046E-06 | 2.3792E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.29 | mm | 0.0212 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.93 | mm | 0.0394 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -42.43 | mm | 0.339 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.84 | mm | 0.0307 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.65 | mm | 0.0292 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms,
  wavelength.
