# Zoom lens, 9 elements, 0.865 to 1.825 mm, f/4.01 to 6.04

- lens: US10967794B2/example-4
- source: US10967794B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.865 to 1.825
- f_number: 4.01 to 6.04
- half_field_deg: 110 to 52.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device having zoom lens system, and vehicle having imaging device". It has 9
elements and 7 aspheric surfaces. The focal length is 0.865 to 1.825 mm at f/4.01 to 6.04, with a
half field of 110 to 52.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 0.865 | 4.00617 | 110 | 4.826 | 1.9924 |
| 2 | 1.8254 | 6.04085 | 52.699 | 1.026 | 5.7924 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.8645 | 1.2403 | 2.001 / 29.1 | element 1 |
| 2 | 5.3973 | 5.1834 | air |  |
| 3 | -104.4216 | 0.7662 | 1.8047 / 41 | element 2, asphere |
| 4 | 1.8179 | 1.0519 | air | asphere |
| 5 | 5.1971 | 1.7331 | 2.1042 / 17 | element 3 |
| 6 | 30.2286 | d6 | air |  |
| 7 | 3.7934 | 2.232 | 1.9515 / 29.8 | element 4, asphere |
| 8 | 67.1727 | 0.1007 | air | asphere |
| 9 | infinity | 0.2599 | air | stop |
| 10 | -7.9943 | 0.3755 | 1.772 / 50 | element 5, asphere |
| 11 | -1.8445 | 0.005 | 1.56732 / 42.8 | element 6 |
| 12 | -1.8445 | 0.3 | 2.00272 / 19.3 | element 7 |
| 13 | 77.5773 | 0.3066 | air |  |
| 14 | 15.2749 | 0.5224 | 1.58144 / 40.9 | element 8 |
| 15 | -3.5993 | d15 | air |  |
| 16 | 8.0353 | 1.4847 | 1.80998 / 40.9 | element 9, asphere |
| 17 | -4.4855 | 0.9036 | air | asphere |
| 18 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 600 | -5.37061E-03 | 4.61858E-04 | -2.02896E-05 | 4.05338E-07 | 4.52849E-21 |
| 4 | -0.7248 | -1.92756E-02 | 5.70648E-04 | 2.40775E-05 | -6.23575E-06 | 0 |
| 7 | -4.28166 | 1.01131E-02 | -3.21492E-03 | 1.67172E-03 | -4.19872E-04 | 0 |
| 8 | 0 | -1.72318E-02 | -1.61759E-02 | 3.67025E-02 | -2.9733E-02 | 0 |
| 10 | 48.72 | -2.64065E-02 | -5.66206E-03 | 1.67805E-01 | -3.93868E-01 | 0 |
| 16 | -0.264392 | -1.84968E-03 | 6.3955E-04 | -1.0979E-04 | 1.56268E-06 | 0 |
| 17 | -0.0334123 | 1.36615E-02 | -7.07646E-04 | -1.51665E-05 | -6.3315E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.865 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.8254 | mm | 0.0073 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 52.699 deg, position 2 | 2.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 1.8872 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
