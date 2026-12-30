# Zoom lens, 21 elements, 4.19 to 8.38 mm, f/2.1 to 4.2

- lens: US6922285B2/example-3
- source: US6922285B2
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.19 to 8.38
- f_number: 2.1 to 4.2
- half_field_deg: 35.6 to 19.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system for photographing stereoscopic
image, and stereoscopic image photographing apparatus having the optical system". It has 21 elements
with spherical surfaces only. The focal length is 4.19 to 8.38 mm at f/2.1 to 4.2, with a half field
of 35.6 to 19.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 | d27 | d29 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.19 | 2.1 | 35.6 | 29.39 | 4.65 | 1.84 | 3.18 | 2.247534 |
| 2 | 8.38 | 4.2 | 19.9 | 3.04 | 14.1 | 18.74 | 3.18 | 2.241799 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.27 | 2.37 | 1.72515 / 29.2 | element 1 |
| 2 | 330.486 | 0.2 | air |  |
| 3 | 21.431 | 0.7 | 1.883 / 40.8 | element 2 |
| 4 | 10.91 | 6.22 | air |  |
| 5 | -1085.209 | 1.2 | 1.7859 / 44.2 | element 3 |
| 6 | 13.449 | 33 | air |  |
| 7 | infinity | 18 | 1.60311 / 60.6 | element 4 |
| 8 | infinity | 0.75 | air |  |
| 9 | infinity | 6.2 | air | stop |
| 10 | -50.226 | 1.78 | 1.834 / 37.2 | element 5 |
| 11 | -19.098 | 0.9 | 1.48749 / 70.2 | element 6 |
| 12 | 94.439 | d12 | air |  |
| 13 | -15.879 | 1.53 | 1.51742 / 52.4 | element 7 |
| 14 | -18.029 | 0.2 | air |  |
| 15 | 628.911 | 2.46 | 1.51633 / 64.1 | element 8 |
| 16 | -60.908 | 0.2 | air |  |
| 17 | 86.213 | 2.43 | 1.60311 / 60.6 | element 9 |
| 18 | -218.347 | d18 | air |  |
| 19 | 27.393 | 4.97 | 1.497 / 81.5 | element 10 |
| 20 | 91.863 | 1.8 | 1.58476 / 62.3 | element 11 |
| 21 | 47.174 | 0.3 | air |  |
| 22 | 21.329 | 4.5 | 1.497 / 81.5 | element 12 |
| 23 | -151.684 | 2.21 | air |  |
| 24 | 60.501 | 1 | 1.834 / 37.4 | element 13 |
| 25 | 12.182 | 6.01 | 1.48749 / 70.2 | element 14 |
| 26 | -16.707 | 0.9 | 1.834 / 37.4 | element 15 |
| 27 | -101.409 | d27 | air |  |
| 28 | -286.374 | 1.55 | 1.48749 / 70.2 | element 16 |
| 29 | -45.71 | d29 | air |  |
| 30 | infinity | 0.81 | 1.55 / 60 | element 17 |
| 31 | infinity | 1.6 | 1.52 / 69 | element 18 |
| 32 | infinity | 0.57 | 1.55 / 60 | element 19 |
| 33 | infinity | 20 | 1.58913 / 61.1 | element 20 |
| 34 | infinity | 0.8 | 1.51633 / 64.1 | element 21 |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.19 | mm | 0.0168 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 8.38 | mm | 0.0335 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One of the two equal lenses for the two eyes. The two light paths are joined by mirrors between
  the front group and the stop; the table is the unfolded path.
- The last space printed as variable (d29) is for focusing; it is printed for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
