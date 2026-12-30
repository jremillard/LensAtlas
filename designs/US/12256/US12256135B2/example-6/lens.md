# Camera lens, 7 elements, 10.39 mm, f/2.86

- lens: US12256135B2/example-6
- source: US12256135B2
- example: Example 6, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.39
- f_number: 2.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 7 elements and 6 aspheric surfaces. The focal length is 10.39 mm at f/2.86.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 4 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.182 | 0.26 | 1.5927 / 35.3 | element 1 |
| 2 | 7.573 | 1.16 | 1.91082 / 35.2 | element 2 |
| 3 | -15.973 | 0.36 | air |  |
| 4 | infinity | 0.95 | air | stop |
| 5 | 5.201 | 1.28 | 1.8707 / 40.7 | element 3 |
| 6 | -11.975 | 0.18 | 1.76182 / 26.5 | element 4 |
| 7 | 4.561 | 0.76 | air |  |
| 8 | -85.757 | 0.61 | 1.535 / 56 | element 5, asphere |
| 9 | -3646.869 | 1.98 | air | asphere |
| 10 | -4.133 | 1.32 | 1.535 / 56 | element 6, asphere |
| 11 | -3.726 | 0.08 | air | asphere |
| 12 | 6.434 | 1.79 | 1.535 / 56 | element 7, asphere |
| 13 | 8.046 | 4.827713 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 7.31285E-03 | -2.15591E-02 | 2.05408E-02 | -1.45344E-02 | 4.98873E-03 | -6.45412E-04 | 0 |
| 9 | 0 | 6.84598E-03 | -1.38627E-02 | 1.26489E-02 | -7.94143E-03 | 2.30518E-03 | -2.15749E-04 | 0 |
| 10 | -18.311 | -4.506E-03 | -1.28739E-02 | 1.51074E-02 | -6.60464E-03 | 1.45049E-03 | -1.38472E-04 | 0 |
| 11 | -4.49148 | 3.87383E-02 | -4.7851E-02 | 2.75181E-02 | -9.42635E-03 | 1.8921E-03 | -1.74438E-04 | 0 |
| 12 | -53.8183 | 5.16366E-02 | -3.5953E-02 | 1.29027E-02 | -3.36121E-03 | 6.49569E-04 | -8.55245E-05 | 6.80215E-06 |
| 13 | -22.5124 | 1.55469E-02 | -2.20658E-02 | 1.34176E-02 | -5.43967E-03 | 1.38383E-03 | -2.11458E-04 | 1.77223E-05 |

| surface | A10 |
|---|---|
| 8 | 0 |
| 9 | 0 |
| 10 | 5.89377E-07 |
| 11 | 6.95369E-07 |
| 12 | -2.45687E-07 |
| 13 | -6.20841E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.39 | mm | 0.0416 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.83 | mm | 0.0193 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
