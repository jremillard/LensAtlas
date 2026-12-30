# Wide-angle lens, 6 elements, 3.107 mm, f/2.24

- lens: US11803036B2/embodiment-2
- source: US11803036B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.107
- f_number: 2.24
- half_field_deg: 54.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.107 mm at f/2.24, with a half field of
54.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.371 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.628 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.628 | air | printed place of the stop |
| 2 | 11.978 | 0.257 | 1.5346 / 55.69 | 1 in the patent, element 1, asphere |
| 3 | 2.064 | 0.452 | air | 2 in the patent, asphere |
| 4 | 2.533 | 0.771 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -3.94 | 0.302 | air | 4 in the patent, asphere |
| 6 | 6.154 | 0.299 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 2.781 | 0.2 | air | 6 in the patent, asphere |
| 8 | 11.931 | 1.084 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -1.477 | 0.197 | air | 8 in the patent, asphere |
| 10 | 4.216 | 0.412 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 2.131 | 0.401 | air | 10 in the patent, asphere |
| 12 | 1.259 | 0.456 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 0.807 | 0.5 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.524 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -39.645 | 1.9272E-01 | -7.2851E-02 | -2.4866E-01 | 1.0074E+00 | -1.9602E+00 | 2.2525E+00 | -1.5559E+00 |
| 3 | 3.6649 | 2.9248E-01 | -3.6795E-01 | 4.8768E-01 | 7.6716E+00 | -5.4308E+01 | 1.6753E+02 | -2.7551E+02 |
| 4 | 0.75602 | -1.4232E-02 | 4.581E-01 | -3.8374E+00 | 1.9253E+01 | -6.1751E+01 | 1.2428E+02 | -1.5187E+02 |
| 5 | 14.554 | -1.0945E-01 | 3.7176E-02 | -1.0541E-01 | 6.248E-02 | 6.5755E-01 | -1.9388E+00 | 2.2972E+00 |
| 6 | -234.25 | -3.5434E-01 | 4.7164E-01 | -1.3713E+00 | 2.6346E+00 | -3.4733E+00 | 3.3257E+00 | -2.2062E+00 |
| 7 | -91.891 | -1.3736E-01 | 7.0333E-02 | -1.3448E-01 | 2.1273E-01 | -2.2042E-01 | 1.9907E-01 | -1.3187E-01 |
| 8 | 2.9561 | -1.8591E-01 | 4.5614E-01 | -6.3647E-01 | 5.8253E-01 | -3.3691E-01 | 1.1383E-01 | -1.7561E-02 |
| 9 | -0.89891 | -9.8277E-02 | 3.2401E-01 | -5.0961E-01 | 5.3795E-01 | -3.7121E-01 | 1.6767E-01 | -4.7254E-02 |
| 10 | 1.4206 | -2.6291E-02 | 2.7221E-03 | -6.4482E-02 | 6.2079E-02 | -2.5395E-02 | 2.9091E-03 | 9.2296E-04 |
| 11 | -2.8564 | 3.0796E-02 | -1.3566E-01 | 1.0961E-01 | -5.0352E-02 | 1.3998E-02 | -2.3085E-03 | 2.0783E-04 |
| 12 | -7.3625 | -2.0142E-01 | 8.2818E-02 | -2.8302E-02 | 1.1157E-02 | -3.3878E-03 | 6.3824E-04 | -7.0487E-05 |
| 13 | -4.1922 | -1.7283E-01 | 1.0081E-01 | -4.4117E-02 | 1.3521E-02 | -2.7213E-03 | 3.4965E-04 | -2.7635E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.9791E-01 | -9.8177E-02 |
| 3 | 2.3439E+02 | -8.1281E+01 |
| 4 | 1.028E+02 | -2.9509E+01 |
| 5 | -1.4083E+00 | 4.551E-01 |
| 6 | 8.3314E-01 | -9.3239E-02 |
| 7 | 4.89E-02 | -6.2666E-03 |
| 8 | -4.3877E-04 | 3.4034E-04 |
| 9 | 7.4332E-03 | -4.9403E-04 |
| 10 | -2.8467E-04 | 2.1126E-05 |
| 11 | -7.905E-06 | 5.4273E-09 |
| 12 | 4.209E-06 | -1.0532E-07 |
| 13 | 1.2271E-06 | -2.3492E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.107 | mm | 0.0124 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 54.9 deg | 3.711 | mm | 0.0742 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 3.79234): IH 3.711 is the same nominal sensor half diagonal
  for all embodiments; the printed design does not reproduce it exactly at the stated FOV (or the
  edge ray cannot be traced).
- Corrected on 2026-12-30: the stop is 0.371 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.628 leads there. At half to two thirds of the field the
  light spot is now 76 micrometers (rms radius); before, it was 160.
