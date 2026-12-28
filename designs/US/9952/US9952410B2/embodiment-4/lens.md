# Wide-angle lens, 6 elements, 1.24 mm, f/2.2

- lens: US9952410B2/embodiment-4
- source: US9952410B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.24
- f_number: 2.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.24 mm at f/2.2, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.413 | 0.6 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.286 | 1.922 | air | asphere |
| 3 | -2.24 | 1.5 | 1.639 / 23.3 | element 2, asphere |
| 4 | -2.608 | 0.849 | air | asphere |
| 5 | 2.859 | 0.579 | 1.544 / 55.9 | element 3, asphere |
| 6 | -2.104 | -0.155 | air | asphere |
| 7 | infinity | 0.716 | air | stop |
| 8 | -2.983 | 0.556 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.87 | 0.045 | air | asphere |
| 10 | -1.107 | 0.289 | 1.66 / 20.4 | element 5, asphere |
| 11 | 17.868 | 0.042 | air | asphere |
| 12 | -17.259 | 0.805 | 1.544 / 55.9 | element 6, asphere |
| 13 | -2.645 | 1 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.45331 | 2.9919E-03 | -6.1321E-04 | 4.2433E-05 | -1.1064E-06 | 0 | 0 |
| 2 | -0.42807 | -4.5597E-03 | -8.2262E-03 | 4.8312E-03 | -2.1728E-03 | 0 | 0 |
| 3 | -0.2748 | -3.6969E-02 | 2.9598E-02 | 3.8037E-03 | -5.1683E-03 | 8.9896E-04 | 0 |
| 4 | -2.2372 | 5.8007E-03 | 2.3265E-02 | 7.8159E-03 | -8.5664E-03 | 5.1265E-03 | 0 |
| 5 | -10.109 | 1.9953E-02 | 4.3551E-02 | -1.569E-01 | 2.3395E-01 | -1.766E-01 | 0 |
| 6 | -11.342 | -1.8338E-01 | 2.0031E-01 | -1.5988E-01 | 2.2522E-02 | -5.3636E-03 | 0 |
| 8 | -1.7884 | 9.6899E-03 | 1.8496E-01 | -1.8385E-01 | -1.6563E-01 | 1.0102E-01 | 0 |
| 9 | -2.8543 | 5.0871E-01 | -1.296E+00 | 1.8135E+00 | -1.2768E+00 | 3.1478E-01 | 0 |
| 10 | -1.218 | 4.5497E-01 | -1.4942E+00 | 2.448E+00 | -1.7043E+00 | 4.1829E-01 | 0 |
| 11 | -33.112 | 7.7111E-02 | -1.6968E-01 | 2.4522E-01 | -1.273E-01 | 2.0458E-02 | 0 |
| 12 | -90 | 4.6102E-01 | -5.4704E-01 | 4.3032E-01 | -2.1227E-01 | 6.0712E-02 | -7.65E-03 |
| 13 | -10.047 | 5.4581E-02 | 3.4272E-02 | 1.0845E-02 | -5.416E-02 | 3.4556E-02 | -6.7148E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.24 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.81 | mm | 0.0225 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 42.25 | mm | 0.338 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.07 | mm | 0.0166 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.57 | mm | 0.0126 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.64 | mm | 0.0451 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
