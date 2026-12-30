# Optical disc lens or collimator, 5 elements, 5.68 mm, f/2.06

- lens: US8269878B2/example-7
- source: US8269878B2
- example: Example 7, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.68
- f_number: 2.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.68 mm at f/2.06.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.342 | 1.06 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -58.079 | 0.01 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 4.677 | 0.39 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.229 | 0.82 | air | asphere |
| 6 | -7.86 | 0.4 | 1.632 / 23.4 | element 3, asphere |
| 7 | -9.548 | 0.05 | air | asphere |
| 8 | -8.402 | 1.85 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.529 | 0.47 | air | asphere |
| 10 | -16.141 | 0.56 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 1.875 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.23047 | 8.9763E-05 | 1.7308E-03 | -1.6946E-03 | 1.0607E-03 | -3.1325E-04 | 4.9546E-05 | -2.356E-06 |
| 2 | -29.994 | 9.8771E-03 | 1.1567E-03 | -9.1467E-04 | 2.1042E-04 | -1.3949E-04 | 5.7385E-05 | -2.097E-06 |
| 4 | 6.2552 | -4.0944E-02 | 1.6012E-02 | -9.0175E-03 | 2.5719E-03 | -3.0065E-04 | -6.4825E-05 | 0 |
| 5 | -4.0017 | -2.233E-03 | 1.2835E-02 | -9.479E-03 | 5.2031E-03 | -1.152E-03 | 1.1035E-05 | 0 |
| 6 | 32 | -5.1804E-02 | -1.1134E-02 | 2.6388E-03 | -1.5859E-03 | 4.1871E-04 | 5.6801E-04 | 0 |
| 7 | 23.502 | -2.7913E-02 | -1.8212E-03 | -4.6301E-04 | 8.0285E-04 | 2.0144E-04 | -3.6715E-05 | 0 |
| 8 | -13.644 | 1.0267E-02 | 1.6826E-03 | -1.0129E-04 | -7.8692E-05 | 5.775E-06 | -1.049E-06 | 0 |
| 9 | -4.0404 | -3.9458E-02 | 1.363E-02 | -2.6403E-03 | 3.5834E-04 | -1.4324E-05 | -1.791E-06 | 0 |
| 10 | -24.851 | -4.2443E-02 | 9.5223E-03 | -5.3673E-04 | -1.9538E-04 | 3.7876E-05 | -2.048E-06 | 0 |
| 11 | -8.0235 | -3.1123E-02 | 6.4172E-03 | -9.7433E-04 | 8.3458E-05 | -4.354E-06 | 1.15E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.68 | mm | 0.0227 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.81 | mm | 0.006 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.796371). The
  patent means something else, or the number was misread.
