# Wide-angle lens, 5 elements, 1.66 mm, f/2.07

- lens: US9417438B2/embodiment-4
- source: US9417438B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.66
- f_number: 2.07
- half_field_deg: 46.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.66 mm at f/2.07, with a half field of 46.7 degrees.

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
- Half field: 46.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.101 | 0.36 | 1.544 / 55.9 | element 1, asphere |
| 2 | 5.986 | 0.305 | air | asphere |
| 3 | infinity | 0.047 | air | stop |
| 4 | 27.942 | 0.38 | 1.544 / 55.9 | element 2, asphere |
| 5 | 68.064 | 0.033 | air | asphere |
| 6 | 1.762 | 0.23 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.001 | 0.074 | air | asphere |
| 8 | -6.88 | 0.78 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.527 | 0.03 | air | asphere |
| 10 | 0.96 | 0.27 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.432 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0699 | 3.7069E-01 | -3.9304E-01 | 9.2317E-01 | -1.2306E+00 | 1.1439E+00 | -4.3543E-01 | 0 |
| 2 | -28.871 | 8.1185E-01 | -2.1252E+00 | 8.0748E+00 | -1.5135E+01 | 1.1567E+01 | -3.0412E+00 | 0 |
| 4 | -90 | -7.3995E-02 | -2.5565E+00 | 1.8767E+01 | -9.4448E+01 | 0 | 0 | 0 |
| 5 | -90 | -2.7051E+00 | 1.2448E+01 | -6.4586E+01 | 1.8093E+02 | -2.2602E+02 | 0 | 0 |
| 6 | 3.5862 | -2.7872E+00 | 9.2972E+00 | -4.4462E+01 | 1.2685E+02 | -1.5898E+02 | 7.0505E+01 | 0 |
| 7 | -2.8802 | -2.5318E-01 | -1.6501E+00 | 1.0308E+01 | -3.1942E+01 | 4.6718E+01 | -2.4655E+01 | 0 |
| 8 | 23.684 | 5.6889E-01 | -1.8595E+00 | 7.5351E+00 | -2.1489E+01 | 3.034E+01 | -1.6092E+01 | 0 |
| 9 | -2.0357 | 3.0666E-01 | -2.6827E+00 | 7.696E+00 | -1.2635E+01 | 1.2589E+01 | -5.1986E+00 | 0 |
| 10 | -11.952 | -1.7088E-02 | -1.8572E+00 | 4.8009E+00 | -6.6202E+00 | 4.9355E+00 | -1.8013E+00 | 2.4763E-01 |
| 11 | -3.8421 | -4.3891E-01 | 2.8964E-01 | 2.2389E-02 | -2.9739E-01 | 2.7277E-01 | -1.0724E-01 | 1.6202E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.66 | mm | 0.00664 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 55.47 | mm | 0.444 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 86.82 | mm | 0.695 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.8 | mm | 0.134 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.01 | mm | 0.00808 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.53 | mm | 0.0122 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
