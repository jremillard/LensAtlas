# Miniature camera lens, 6 elements, 3.33 mm, f/2.35

- lens: US9354426B2/embodiment-1
- source: US9354426B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.35
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION., LTD. from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.33 mm at f/2.35, with a half field of
39.4 degrees.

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
- Half field: 39.4 degrees.
- For the values from Zemax: entrance pupil diameter 1.41636 mm (3.32845 / 2.35), as in that model.
- For the spot sizes: wavelengths 0.486133, 0.587562 and 0.656273 um with equal weight. The rays are
  the center of the pupil and 6 rings of 6, 12, ... 36 rays, equally spaced in radius and angle.
  Use these indices (see Notes):

  | material | 0.486133 um | 0.587562 um | 0.656273 um |
  |---|---|---|---|
  | 1.544 / 55.9 | 1.55079 | 1.544 | 1.54105 |
  | 1.64 / 23.3 | 1.65961 | 1.64 | 1.63216 |
  | 1.535 / 56.3 | 1.54163 | 1.535 | 1.53212 |
  | 1.517 / 64.2 | 1.52261 | 1.517 | 1.51454 |
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.118 | air | stop |
| 2 | 1.952 | 0.398 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.978 | 0.069 | air | asphere |
| 4 | 2.003 | 0.28 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.167 | 0.205 | air | asphere |
| 6 | 4.143 | 0.551 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.947 | 0.211 | air | asphere |
| 8 | -0.969 | 0.421 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.089 | 0.03 | air | asphere |
| 10 | 3.867 | 1.105 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.847 | 0.03 | air | asphere |
| 12 | -16.711 | 0.44 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.785 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.235 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.1201 | 3.5988E-03 | 3.7387E-01 | -1.3929E+00 | 1.4094E+00 | 2.0282E+00 | -3.6199E+00 |
| 3 | -20 | -1.7492E-01 | 9.8443E-02 | 6.6244E-01 | -1.7257E+00 | 6.6955E-01 | -3.4243E-01 |
| 4 | -12.382 | -2.6551E-01 | 5.7642E-01 | -1.1253E+00 | 1.1555E+00 | 1.4439E-02 | -1.9141E+00 |
| 5 | -3.006 | -2.5306E-01 | 3.1573E-01 | -2.1258E-01 | 9.4103E-02 | -2.7001E-01 | 1.111E-01 |
| 6 | 1 | -1.468E-01 | -1.9199E-02 | 1.1489E-01 | -1.691E-01 | -1.1287E-01 | 1.2615E-01 |
| 7 | 0 | -4.4328E-02 | -1.6599E-01 | 4.8223E-02 | 9.4653E-03 | 1.2137E-02 | -8.1558E-03 |
| 8 | -1.4213 | 3.3847E-01 | -8.7891E-01 | 1.1445E+00 | -9.1578E-01 | 5.9482E-01 | -2.0143E-01 |
| 9 | -3.0569 | 1.4102E-01 | -2.7755E-01 | 3.2138E-01 | -2.4968E-01 | 1.2901E-01 | -2.7976E-02 |
| 10 | -6.3368 | -1.6984E-01 | 1.4944E-01 | -9.9124E-02 | 1.3353E-02 | 1.6198E-03 | 1.2524E-03 |
| 11 | -4.2091 | -6.7672E-02 | -3.0645E-02 | 1.0444E-01 | -8.3869E-02 | 2.6536E-02 | -2.7869E-03 |
| 12 | -20 | -1.3442E-01 | 3.8933E-02 | -6.2383E-03 | 7.5356E-04 | 2.2005E-04 | -5.2957E-05 |
| 13 | -5.1631 | -7.5325E-02 | 2.4095E-02 | -5.892E-03 | 1.0269E-03 | -1.1564E-04 | 5.9417E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.16 | mm | 0.0733 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 24.92 | mm | 0.199 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.31 | mm | 0.0265 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.42 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.39 | mm | 0.0111 | printed | TABLE-US-00001 or the text next to it |
| working_f_number | working F-number: 1 / (2 sin u) of the real ray at the pupil edge | axis, 0.5876 um | 2.36092 |  | 0.0024 | zemax | Zemax OpticStudio 21.3.2 in the video, 18:22 |
| image_height_28 | height of the chief ray on the image plane | 28 degrees, 0.5876 um | 1.806 | mm | 0.0181 | zemax | Zemax OpticStudio 21.3.2 in the video, 18:22 |
| image_height_39.4 | height of the chief ray on the image plane | 39.4 degrees, 0.5876 um | 2.801 | mm | 0.028 | zemax | Zemax OpticStudio 21.3.2 in the video, 18:22 |
| spot_rms_0 | RMS spot radius about the chief ray at 0.5876 um | axis, three wavelengths | 1.789 | um | 0.018 | zemax | Zemax OpticStudio 21.3.2 in the video, 18:22 |
| spot_max_0 | largest spot radius about the chief ray at 0.5876 um | axis, three wavelengths | 3.665 | um | 0.037 | zemax | Zemax OpticStudio 21.3.2 in the video, 18:22 |
| spot_rms_28 | RMS spot radius about the chief ray at 0.5876 um | 28 degrees, three wavelengths | 11.166 | um | 0.112 | zemax | Zemax OpticStudio 21.3.2 in the video, 18:22 |
| spot_max_28 | largest spot radius about the chief ray at 0.5876 um | 28 degrees, three wavelengths | 36.297 | um | 0.363 | zemax | Zemax OpticStudio 21.3.2 in the video, 18:22 |
| spot_rms_39.4 | RMS spot radius about the chief ray at 0.5876 um | 39.4 degrees, three wavelengths | 12.106 | um | 0.121 | zemax | Zemax OpticStudio 21.3.2 in the video, 18:22 |
| spot_max_39.4 | largest spot radius about the chief ray at 0.5876 um | 39.4 degrees, three wavelengths | 45.023 | um | 0.45 | zemax | Zemax OpticStudio 21.3.2 in the video, 18:22 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The values with evidence `zemax` are not from the patent. Stephen Remillard entered this lens in
  Zemax OpticStudio and shows the results in the video "Smartphone Camera Lens Design: A Patent Study",
  https://www.youtube.com/watch?v=1aCXMBP8_3I. An AI read them from the screen at the time given;
  [source.md](../source.md) has the channel and the dates. The video uses
  the later patent US 11,561,375 of the same family, whose first embodiment has the same table. Only
  results for the index and Abbe number of the patent are used, not those for other plastics or
  after his optimization.
- Zemax does not say which dispersion curve it uses for an index and an Abbe number, and the spot sizes
  depend on it. With a two-term Cauchy curve a separate ray trace gave spots up to 4% smaller off the
  axis and 11% smaller on the axis. With the Buchdahl curve all six agree with the video within 0.4%,
  so the indices in the System section are from that curve. They are a choice, not a value of the
  patent or the video. The tolerance is 1%. This was settled after a first run of the packages with
  their own curves.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
