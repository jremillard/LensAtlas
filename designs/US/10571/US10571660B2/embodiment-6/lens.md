# Wide-angle lens, 5 elements, 2.24 mm, f/2.12

- lens: US10571660B2/embodiment-6
- source: US10571660B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: 2.12
- half_field_deg: 45.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
2.24 mm at f/2.12, with a half field of 45.4 degrees.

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
- Half field: 45.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 1.644 | 0.389 | 1.544 / 55.9 | element 1, asphere |
| 3 | infinity | 0.206 | air | asphere |
| 4 | -4.111 | 0.516 | 1.511 / 56.8 | element 2, asphere |
| 5 | -1.476 | 0.165 | air | asphere |
| 6 | -0.546 | 0.339 | 1.669 / 19.5 | element 3, asphere |
| 7 | -0.667 | 0.03 | air | asphere |
| 8 | 1.369 | 0.2 | 1.669 / 19.5 | element 4, asphere |
| 9 | 0.606 | 0.03 | air | asphere |
| 10 | 0.597 | 0.493 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.194 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.326 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.6445 | -1.8976E-01 | 3.9351E-01 | 1.774E+00 | -4.8008E+01 | 2.256E+02 | -4.1933E+02 | 2.256E+02 |
| 3 | 0 | -2.3426E-01 | -5.6776E-01 | -4.663E+00 | 5.027E+01 | -2.417E+02 | 5.2919E+02 | -4.4689E+02 |
| 4 | -39.67 | -6.1748E-01 | 1.3706E+00 | -1.9664E+01 | 1.1003E+02 | -3.7929E+02 | 6.9021E+02 | -5.0075E+02 |
| 5 | -15.776 | -1.412E+00 | 3.1408E+00 | -8.7572E+00 | 1.4966E+01 | -1.2781E+01 | 5.1882E+00 | -8.0166E-01 |
| 6 | -2.3584 | -1.8104E+00 | 6.6705E+00 | -1.5633E+01 | 2.1969E+01 | -1.5686E+01 | 5.1344E+00 | -6.0533E-01 |
| 7 | -1.7053 | -4.878E-01 | 1.639E+00 | -3.0115E+00 | 4.1132E+00 | -4.4031E+00 | 3.0896E+00 | -8.5153E-01 |
| 8 | -2.6152 | -3.1367E-01 | 3.8325E-02 | 3.1383E-01 | -8.3631E-01 | 8.3181E-01 | -3.5389E-01 | 5.1955E-02 |
| 9 | -3.6124 | -4.5464E-01 | 5.9928E-01 | -6.94E-01 | 4.9198E-01 | -1.9378E-01 | 3.8947E-02 | -3.1018E-03 |
| 10 | -4.0746 | -2.9623E-01 | 2.8802E-01 | -2.1759E-01 | 1.2059E-01 | -4.5065E-02 | 9.2958E-03 | -7.6502E-04 |
| 11 | -7.2224 | -5.5188E-02 | 3.716E-03 | 1.4945E-02 | -1.2564E-02 | 4.2009E-03 | -7.0667E-04 | 4.7235E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.00896 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 36.12 | mm | 0.289 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 36.5731): thick steep meniscus of weak power; the
  printed f3 (1-2% off) is within its sensitivity to the rounded radii and index.
