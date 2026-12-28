# Miniature camera lens, 5 elements, 3.74 mm, f/2.39

- lens: US9036275B2/example-4
- source: US9036275B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.39
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KONICA MINOLTA, INC. from the patent "Image optical system, imaging
device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.74
mm at f/2.39.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 1.528 | 0.62 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -12.79 | 0.05 | air | asphere |
| 4 | 1000 | 0.27 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 2.531 | 0.34 | air | asphere |
| 6 | 3.219 | 0.32 | 1.6347 / 23.9 | element 3, asphere |
| 7 | 3.675 | 0.44 | air | asphere |
| 8 | -8.967 | 0.7 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.036 | 0.26 | air | asphere |
| 10 | -1.822 | 0.45 | 1.5305 / 55.7 | element 5, asphere |
| 11 | 1.931 | 0.4 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.38899 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.22757 | -7.0377E-03 | -6.5062E-03 | -4.9019E-02 | 2.1522E-02 | 1.2909E-02 | -7.5246E-02 |
| 3 | -29.996 | 5.6998E-03 | -9.361E-02 | 4.4027E-02 | -4.5548E-02 | -5.6013E-02 | 4.9096E-02 |
| 4 | -29.991 | 1.8247E-02 | 6.9762E-02 | -1.2346E-01 | 2.9252E-02 | 9.0823E-02 | -2.743E-02 |
| 5 | -11.039 | 8.2827E-02 | 7.3444E-02 | -1.9375E-02 | -1.3815E-02 | 1.0918E-02 | 4.3951E-02 |
| 6 | -1.3597 | -1.665E-01 | 3.9579E-02 | 1.9115E-02 | -4.3776E-02 | 5.3929E-02 | -3.4995E-02 |
| 7 | -27.903 | -6.0605E-02 | -3.2841E-02 | 1.5432E-02 | 1.5738E-02 | 1.8178E-03 | -3.7748E-03 |
| 8 | 28.536 | -1.359E-02 | 4.1805E-02 | -3.8477E-02 | -2.634E-03 | 1.0806E-02 | -2.3676E-03 |
| 9 | -2.9942 | -4.7786E-03 | 5.7292E-02 | -2.0301E-02 | -8.6708E-04 | 1.3247E-03 | -1.6096E-04 |
| 10 | -9.2067 | -5.4775E-02 | 1.8282E-02 | 1.6077E-04 | -4.4227E-04 | -7.6147E-06 | 6.9507E-06 |
| 11 | -11.07 | -6.6057E-02 | 1.9574E-02 | -4.3202E-03 | 3.7037E-04 | -1.1757E-05 | 1.138E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 2.855 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
