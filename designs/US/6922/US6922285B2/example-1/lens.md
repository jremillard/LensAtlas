# Zoom lens, 20 elements, 4.15 to 8.3 mm, f/2.1 to 4.1

- lens: US6922285B2/example-1
- source: US6922285B2
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.15 to 8.3
- f_number: 2.1 to 4.1
- half_field_deg: 35.9 to 20
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system for photographing stereoscopic
image, and stereoscopic image photographing apparatus having the optical system". It has 20 elements
with spherical surfaces only. The focal length is 4.15 to 8.3 mm at f/2.1 to 4.1, with a half field
of 35.9 to 20 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 | d25 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.15 | 2.1 | 35.9 | 24.8 | 1 | 1.77 | 3.2 | 2.224562 |
| 2 | 8.3 | 4.1 | 20 | 3.37 | 3.55 | 20.66 | 3.2 | 2.203639 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.689 | 4.29 | 1.72151 / 29.2 | element 1 |
| 2 | 255.382 | 0.2 | air |  |
| 3 | 21.848 | 0.7 | 1.883 / 40.8 | element 2 |
| 4 | 8.918 | 3.63 | air |  |
| 5 | -305.287 | 1.2 | 1.7859 / 44.2 | element 3 |
| 6 | 12.598 | 43 | air |  |
| 7 | infinity | 6.2 | air | stop |
| 8 | -55.286 | 1.91 | 1.834 / 37.2 | element 4 |
| 9 | -19.101 | 0.9 | 1.48749 / 70.2 | element 5 |
| 10 | 72.501 | d10 | air |  |
| 11 | -16.092 | 1.53 | 1.51742 / 52.4 | element 6 |
| 12 | -18.204 | 0.2 | air |  |
| 13 | -1132.196 | 2.17 | 1.51633 / 64.1 | element 7 |
| 14 | -67.789 | 0.1 | air |  |
| 15 | 58.916 | 2.71 | 1.60311 / 60.6 | element 8 |
| 16 | -272.267 | d16 | air |  |
| 17 | 25.146 | 6.14 | 1.497 / 81.5 | element 9 |
| 18 | -59.634 | 1.8 | 1.52249 / 59.8 | element 10 |
| 19 | 45.773 | 0.18 | air |  |
| 20 | 21.957 | 4.09 | 1.497 / 81.5 | element 11 |
| 21 | -249.783 | 3.19 | air |  |
| 22 | 46.875 | 1 | 1.834 / 37.4 | element 12 |
| 23 | 10.913 | 5.69 | 1.48749 / 70.2 | element 13 |
| 24 | -15.645 | 0.9 | 1.834 / 37.4 | element 14 |
| 25 | -151.415 | d25 | air |  |
| 26 | 276.664 | 1.48 | 1.48749 / 70.2 | element 15 |
| 27 | -67.128 | d27 | air |  |
| 28 | infinity | 0.81 | 1.55 / 60 | element 16 |
| 29 | infinity | 1.6 | 1.52 / 69 | element 17 |
| 30 | infinity | 0.57 | 1.55 / 60 | element 18 |
| 31 | infinity | 20 | 1.58913 / 61.1 | element 19 |
| 32 | infinity | 0.8 | 1.51633 / 64.1 | element 20 |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.15 | mm | 0.0166 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 8.3 | mm | 0.0332 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One of the two equal lenses for the two eyes. The two light paths are joined by mirrors between
  the front group and the stop; the table is the unfolded path.
- The last space printed as variable (d27) is for focusing; it is printed for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
