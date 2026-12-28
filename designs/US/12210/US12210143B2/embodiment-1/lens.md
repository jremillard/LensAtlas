# Zoom lens, 5 elements, 10.08 to 19.98 mm, f/3.11 to 5.97

- lens: US12210143B2/embodiment-1
- source: US12210143B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.08 to 19.98
- f_number: 3.11 to 5.97
- half_field_deg: 14.5 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by LARGAN PRECISION CO., LTD. from the patent "Image system lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 10.08 to 19.98 mm at f/3.11 to 5.97, with a half field of 14.5 to 7.2 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 10.08 | 3.11 | 14.5 | 7.331 | 2.93 | 0.962 |
| 2 | 15 | 4.56 | 9.6 | 4.524 | 1.269 | 5.43 |
| 3 | 19.98 | 5.97 | 7.2 | 1.029 | 0.434 | 9.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.325 | air |  |
| 2 | 5.6062 | 0.803 | 1.545 / 56.1 | element 1, asphere |
| 3 | 10.4454 | 0.397 | air | asphere |
| 4 | 8.1886 | 0.6 | 1.566 / 37.4 | element 2, asphere |
| 5 | 4.304 | d5 | air | asphere |
| 6 | infinity | -0.192 | air | stop |
| 7 | 5.3914 | 2.5 | 1.589 / 61.2 | element 3, asphere |
| 8 | -11.8246 | d8 | air | asphere |
| 9 | -6.265 | 1.5 | 1.686 / 18.4 | element 4, asphere |
| 10 | -6.6999 | 0.057 | air | asphere |
| 11 | -39.0733 | 1.49 | 1.544 / 56 | element 5, asphere |
| 12 | 4.6915 | d12 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.23252 | 3.07078E-03 | -1.7161E-03 | 2.59661E-04 | -4.47327E-05 | 6.33579E-06 | -4.74735E-07 | 1.35387E-08 |
| 3 | -0.830766 | 9.68803E-03 | -5.24744E-03 | 7.13188E-04 | -2.69808E-05 | -3.46717E-06 | 4.6611E-07 | -2.30524E-08 |
| 4 | 3.53504 | 1.64692E-02 | -5.16848E-03 | 6.19484E-04 | -2.37088E-05 | 2.42187E-06 | -1.27349E-06 | 1.55905E-07 |
| 5 | -0.58922 | 8.18397E-03 | -1.33631E-03 | -3.07754E-04 | 1.81532E-04 | -3.98512E-05 | 3.97622E-06 | -1.48319E-07 |
| 7 | -0.452867 | -7.41015E-05 | 1.22526E-04 | -2.73497E-05 | -9.62492E-07 | 3.06583E-07 | 0 | 0 |
| 8 | 0 | 1.45636E-03 | -1.71816E-04 | 3.18098E-05 | 3.93051E-05 | -1.29833E-05 | 0 | 0 |
| 9 | -1.69656 | 1.22231E-02 | -1.80384E-03 | -1.14005E-04 | 5.77953E-04 | -1.98114E-04 | 1.825E-05 | 0 |
| 10 | -1.80583 | 2.70114E-02 | -1.973E-02 | 4.84403E-03 | 2.24306E-03 | -9.2733E-04 | 7.98435E-05 | 0 |
| 11 | 0 | 7.79151E-03 | -2.23064E-02 | 3.93037E-03 | 4.75058E-03 | -2.11079E-03 | 3.22273E-04 | -1.95413E-05 |
| 12 | -10.9213 | -4.10824E-03 | -8.89551E-05 | -2.75264E-04 | 2.31002E-04 | -3.28638E-05 | -2.75729E-06 | 5.81412E-07 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 4.72431E-10 |
| 4 | -5.76091E-09 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.08 | mm | 0.0403 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.98 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.98 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.64 | mm | 0.0531 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 348.67 | mm | 2.79 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.61 | mm | 0.0609 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.98 | mm | 0.0799 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- Zoom lens with three zoom states at infinity; Table 1B also prints states focused at 1000 mm,
  without focal lengths, which are not included.
