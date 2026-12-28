# Miniature camera lens, 6 elements, 3.652 mm, f/2

- lens: US10877247B2/embodiment-3
- source: US10877247B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.652
- f_number: 2
- half_field_deg: 43.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.652 mm at f/2, with a half field of
43.88 degrees.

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
- Half field: 43.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.131 | air | stop in the patent, stop |
| 2 | 2.245 | 0.293 | 1.5043 / 68.97 | 1 in the patent, element 1, asphere |
| 3 | 3.654 | 0.047 | air | 2 in the patent, asphere |
| 4 | 4.505 | 0.62 | 1.581 / 61.02 | 3 in the patent, element 2, asphere |
| 5 | 18.135 | 0.039 | air | 4 in the patent, asphere |
| 6 | 5.252 | 0.259 | 1.6244 / 21 | 5 in the patent, element 3, asphere |
| 7 | 2.669 | 0.219 | air | 6 in the patent, asphere |
| 8 | 7.626 | 0.312 | 2.1811 / 69.01 | 7 in the patent, element 4, asphere |
| 9 | -32.098 | 0.527 | air | 8 in the patent, asphere |
| 10 | -3.517 | 0.419 | 1.521 / 69.01 | 9 in the patent, element 5, asphere |
| 11 | -6.247 | 0.212 | air | 10 in the patent, asphere |
| 12 | 1.723 | 1.062 | 1.5056 / 45.7 | 11 in the patent, element 6, asphere |
| 13 | 1.580101 | 0.446 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.44 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.43621 | -2.50539E-02 | -9.710602E-03 | -1.9640179E-02 | 1.2216445E-02 | -9.110507E-03 | 5.654016E-03 | -1.32E-03 |
| 3 | 7.4373 | -2.9397588E-02 | -4.5624904E-02 | 3.4374365E-02 | 3.207284E-03 | -1.358333E-02 | 3.989105E-03 | -1.651935E-03 |
| 4 | 7.2051 | 3.7146025E-02 | -3.2723337E-02 | 9.688847E-03 | 3.9077008E-02 | -3.0347951E-02 | -3.184851E-03 | 8.20211E-04 |
| 5 | -11190 | -2.3323519E-02 | 2.0822993E-02 | -1.4371492E-01 | 6.5755512E-02 | 1.4559881E-02 | -1.2668012E-02 | 1.282378E-03 |
| 6 | 2.8565 | -1.259869E-01 | -3.758634E-03 | -3.5958137E-02 | -3.1242626E-02 | 8.7694726E-02 | -3.152096E-02 | 1.489356E-03 |
| 7 | -13.279 | -2.8413213E-02 | 4.1875173E-02 | -1.2372034E-01 | 1.9768093E-01 | -1.3026771E-01 | 3.1903091E-02 | 3.04228E-04 |
| 8 | -253.5 | 5.289899E-03 | -1.9209152E-02 | 6.49496E-02 | -5.630988E-02 | -1.722243E-03 | 2.528103E-02 | -9.204838E-03 |
| 9 | -12241 | -1.974817E-03 | -7.5907031E-02 | 1.2495172E-01 | -9.787157E-02 | 4.1919602E-02 | -6.852697E-03 | -2.99E-04 |
| 10 | -34.982 | 1.5965448E-01 | -2.8879871E-01 | 3.9175795E-01 | -4.398956E-01 | 3.0450166E-01 | -1.16E-01 | 1.8E-02 |
| 11 | -6.4856 | -9.2811471E-02 | 2.1262293E-01 | -2.6293007E-01 | 1.7423018E-01 | -6.5277451E-02 | 1.267435E-02 | -9.8E-04 |
| 12 | -14.987 | -9.2811471E-02 | 3.1047894E-02 | -3.119529E-03 | 6.84922E-05 | 4.48808E-05 | 8.71875E-07 | -1.44E-06 |
| 13 | -8.1775 | -1.3772181E-01 | 1.5649793E-02 | -2.685844E-03 | 1.84E-04 | 2.89E-06 | -6.46E-07 | -2.99E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.652 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.88 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
