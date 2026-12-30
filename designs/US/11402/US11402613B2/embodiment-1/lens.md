# Miniature camera lens, 6 elements, 3.397 mm, f/2.8

- lens: US11402613B2/embodiment-1
- source: US11402613B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.397
- f_number: 2.8
- half_field_deg: 43.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.397 mm at f/2.8, with a half field of
43.2 degrees.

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
- Half field: 43.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.505 | 0.469 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 8.427 | 0.114 | air | 2 in the patent, asphere |
| 4 | -37.399 | 0.344 | 1.5439 / 55.95 | 3 in the patent, element 2, asphere |
| 5 | -7.313 | 0.19 | air | 4 in the patent, asphere |
| 6 | -2.482 | 0.338 | 1.5672 / 37.49 | 5 in the patent, element 3, asphere |
| 7 | -1.138 | 0.081 | air | 6 in the patent, asphere |
| 8 | -1.688 | 0.291 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 3.726 | 0.13 | air | 8 in the patent, asphere |
| 10 | 3.314 | 0.764 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -3.21 | 0.181 | air | 10 in the patent, asphere |
| 12 | 10.007 | 0.551 | 1.5843 / 28.25 | 11 in the patent, element 6, asphere |
| 13 | 1.398 | 0.3 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.38 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.81975 | -6.8183E-02 | 1.7697E-01 | -1.2436E+00 | 2.0849E+00 | -4.5942E-01 | 6.2028E-01 | -3.1551E+00 |
| 3 | 0 | -1.0889E-01 | 3.7325E-02 | -1.5669E+00 | 3.3346E+00 | 7.9496E-02 | 1.2094E+00 | 7.3228E-04 |
| 4 | 0 | -1.1193E-01 | 1.7313E-02 | -1.7978E+00 | 3.5643E+00 | 1.4867E+00 | -5.6133E-01 | 1.6763E-03 |
| 5 | 0 | -4.771E-02 | -2.0955E-01 | 3.6475E-01 | -1.1472E+00 | -7.1316E-01 | 2.8682E-01 | 3.8316E+00 |
| 6 | 0.37008 | -1.0969E-01 | 1.5069E-01 | -1.8467E-01 | 6.0952E-02 | -7.7552E-01 | -1.6149E+00 | -1.0726E+00 |
| 7 | -5.0103 | -9.9076E-02 | -5.9425E-03 | 1.7691E-02 | 3.3922E-02 | -2.8413E-01 | -2.3551E-01 | 2.2125E-01 |
| 8 | -13.647 | -1.201E-01 | 8.3428E-02 | -9.8046E-01 | 1.6872E+00 | -2.4765E+00 | 2.3313E+00 | -6.9524E-01 |
| 9 | 0 | -6.1997E-02 | -4.6101E-01 | 8.1027E-01 | -6.1382E-01 | -2.2317E-01 | 5.1697E-01 | -1.6839E-01 |
| 10 | 0 | 4.971E-02 | -2.91E-01 | -1.5251E-01 | 1.1695E+00 | -1.6272E+00 | 9.1207E-01 | -1.8141E-01 |
| 11 | -5.544 | 2.0808E-01 | -4.3709E-01 | 4.3621E-01 | -2.406E-01 | 7.4497E-02 | -1.2052E-02 | 7.8759E-04 |
| 12 | 11.319 | -1.37E-01 | -2.1679E-01 | 2.9123E-01 | -1.2141E-01 | 7.9644E-03 | 9.899E-03 | -3.5345E-03 |
| 13 | -2.9248 | -2.5357E-01 | 2.0141E-01 | -1.3571E-01 | 7.1227E-02 | -2.5905E-02 | 6.0328E-03 | -8.4739E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 4.909E-04 | -2.5482E-05 |
| 13 | 6.4919E-05 | -2.0695E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.397 | mm | 0.0136 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.2 deg | 3.238 | mm | 0.0648 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- **Corrected misprint:** the aspheric term A6 of surface 11 is -4.3709E-01, not 4.3709E-01; the
  sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now 0.52, 3, 28, 210 micrometers (rms radius); with the printed value they are 3.7,
  no light, no light, no light. No other single wrong digit, sign or power of ten in the table does
  as well, and the printed focal lengths don't depend on this value.
