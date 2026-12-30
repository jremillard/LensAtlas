# Wide-angle lens, 6 elements, 1.722 mm, f/2.4

- lens: US11966016B2/embodiment-2
- source: US11966016B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.722
- f_number: 2.4
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.722 mm at f/2.4, with a half field of 60
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.593 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.839 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.839 | air | printed place of the stop |
| 2 | -6.432 | 0.246 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 4.475 | 0.593 | air | 2 in the patent, asphere |
| 4 | 2.627 | 0.664 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -1.078 | 0.02 | air | 4 in the patent, asphere |
| 6 | 3.425 | 0.21 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 1.7 | 0.223 | air | 6 in the patent, asphere |
| 8 | -2.803 | 0.553 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -1.866 | 0.108 | air | 8 in the patent, asphere |
| 10 | -45.641 | 0.392 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.067 | 0.096 | air | 10 in the patent, asphere |
| 12 | 1.984 | 0.316 | 1.64 / 23.54 | 11 in the patent, element 6, asphere |
| 13 | 0.588 | 0.321 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.214 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 34.15 | 6.3122E-01 | -8.1873E-01 | 1.2345E+00 | -1.5169E+00 | 1.403E+00 | -9.202E-01 | 2.8243E-01 |
| 3 | -4.6591 | 8.8241E-01 | -8.014E-01 | 2.8162E+00 | -1.0153E+01 | 3.3252E+01 | -5.5649E+01 | 3.1903E+01 |
| 4 | -10.076 | 3.7202E-02 | 3.7248E-01 | -1.3811E+01 | 1.368E+02 | -8.2443E+02 | 2.5614E+03 | -3.3127E+03 |
| 5 | -11.188 | -1.4205E+00 | 5.0214E+00 | -1.7872E+01 | 3.6888E+01 | -4.6818E+01 | 3.2895E+01 | -1.8035E+01 |
| 6 | 20.502 | -7.3125E-01 | 3.6169E-01 | -1.1123E-01 | -3.7161E+00 | -2.0422E+00 | 2.5E+01 | -2.3168E+01 |
| 7 | -13.818 | 1.1795E-01 | -1.8411E+00 | 7.7172E+00 | -1.9692E+01 | 2.936E+01 | -2.3942E+01 | 8.6414E+00 |
| 8 | 6.4926 | 4.4151E-01 | -7.6278E-01 | 5.3441E-01 | 3.7375E+00 | -1.0439E+01 | 1.064E+01 | -3.9838E+00 |
| 9 | -3.0933 | 7.2653E-01 | -4.3339E+00 | 1.0636E+01 | -1.623E+01 | 1.5743E+01 | -8.3752E+00 | 1.7884E+00 |
| 10 | 89.656 | 1.2574E+00 | -4.4106E+00 | 8.4106E+00 | -1.1739E+01 | 1.0903E+01 | -5.8067E+00 | 1.3071E+00 |
| 11 | -2.529 | 1.4979E+00 | -3.6763E+00 | 4.7635E+00 | -3.8726E+00 | 2.0301E+00 | -6.6332E-01 | 1.0362E-01 |
| 12 | -1.4628 | -2.3656E-01 | -1.9985E+00 | 4.3379E+00 | -4.2589E+00 | 2.1616E+00 | -5.1649E-01 | 4.0372E-02 |
| 13 | -3.127 | -5.4761E-01 | 6.0126E-01 | -4.1248E-01 | 1.79E-01 | -4.8055E-02 | 7.1622E-03 | -4.4393E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.722 | mm | 0.00689 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.0 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (no ray gets through): model chief ray fails near the edge (about 55-60
  deg); image height at 50-55 deg is consistent with IH 2.297.
- Corrected on 2026-12-30: the stop is 0.593 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.839 leads there. At half to two thirds of the field the
  light spot is now 5.4 micrometers (rms radius); before, it was 19.
