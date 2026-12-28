# Miniature camera lens, 5 elements, 3.732 mm, f/2.05

- lens: US9448388B2/embodiment-1
- source: US9448388B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.732
- f_number: 2.05
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.732 mm at
f/2.05, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.30784 | air | stop |
| 2 | 1.48285 | 0.587988 | 1.5441 / 56.1 | element 1, asphere |
| 3 | 4.54742 | 0.511659 | air | asphere |
| 4 | -9.33807 | 0.306624 | 1.6425 / 22.465 | element 2, asphere |
| 5 | -12.8028 | 0.366935 | air | asphere |
| 6 | -1.02094 | 0.308255 | 1.6425 / 22.465 | element 3, asphere |
| 7 | -1.2492 | 0.05 | air | asphere |
| 8 | 2.18916 | 0.512923 | 1.5441 / 56.1 | element 4, asphere |
| 9 | -31.3936 | 0.44596 | air | asphere |
| 10 | -2.86353 | 0.328302 | 1.514 / 57.1538 | element 5, asphere |
| 11 | 5.75188 | 0.3 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.58424 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.83479 | 6.89867E-02 | 2.3574E-02 | -4.26369E-02 | 5.63746E-03 | 7.4674E-02 | -6.93116E-02 | -2.04867E-02 |
| 3 | -20.595808 | 2.25678E-02 | -6.1785E-02 | 5.82944E-02 | -2.73938E-02 | -2.45759E-01 | 3.43401E-01 | -1.28084E-01 |
| 4 | 16.674705 | -1.11828E-01 | -6.6288E-02 | -3.3519E-02 | -7.28886E-02 | 4.05955E-02 | 1.60451E-01 | 1.24448E-01 |
| 5 | 11.425456 | -4.19899E-02 | -1.88072E-02 | -6.98321E-02 | -1.13079E-02 | 6.79127E-02 | 2.83769E-02 | -2.45035E-02 |
| 6 | -4.642191 | -7.09315E-02 | 9.6584E-02 | -7.32044E-03 | -8.9674E-02 | -3.70146E-02 | 5.00641E-02 | 7.50413E-02 |
| 7 | -1.197201 | 3.64395E-02 | 2.22356E-02 | 7.09828E-03 | 5.0574E-03 | -4.51124E-04 | -1.84003E-03 | -1.28118E-03 |
| 8 | -20.458388 | -1.75641E-02 | -2.8724E-03 | -2.5636E-04 | 7.39189E-05 | -5.53116E-08 | 8.16043E-06 | 2.10395E-06 |
| 9 | -50 | -7.82211E-04 | -2.4711E-04 | -3.7813E-04 | -1.22232E-04 | -1.50294E-05 | -5.41743E-07 | 2.9882E-07 |
| 10 | -2.907359 | -1.58711E-03 | -3.46504E-03 | 4.52459E-03 | 1.05841E-04 | -5.57252E-04 | 4.41714E-05 | 1.80752E-05 |
| 11 | -50 | -2.46339E-02 | 6.61804E-04 | 1.54143E-04 | -2.83264E-05 | -5.78839E-06 | -2.91861E-07 | 8.25778E-08 |

| surface | A18 |
|---|---|
| 2 | 1.9991E-02 |
| 3 | -2.32031E-02 |
| 4 | -1.94856E-01 |
| 5 | 2.90241E-02 |
| 6 | -5.10392E-02 |
| 7 | 4.09004E-04 |
| 8 | -1.21664E-06 |
| 9 | 2.73321E-07 |
| 10 | -2.27031E-06 |
| 11 | -9.87595E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73172 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.77514 | mm | 0.0302 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -55.2008 | mm | 0.442 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.3893 | mm | 0.147 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.7693 | mm | 0.0302 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.6601 | mm | 0.0293 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
