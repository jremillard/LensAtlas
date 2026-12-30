# Optical disc lens or collimator, 4 elements, 7 mm, f/1.7

- lens: US5087990A/table-1
- source: US5087990A
- example: Table 1, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 1.7
- half_field_deg: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

An optical disc lens or collimator by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent
"Collimator lens of erasable and re-recordable magneto-optical disk system". It has 4 elements with
spherical surfaces only. The focal length is 7 mm at f/1.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.926 | 1.23 | 1.56907 / 71.3 | element 1 |
| 2 | -52.126 | 0.05 | air |  |
| 3 | 3.867 | 1.4 | 1.56907 / 71.3 | element 2 |
| 4 | -18.088 | 1 | 1.84666 / 23.8 | element 3 |
| 5 | 5.551 | 3.897 | air |  |
| 6 | infinity | 0.25 | 1.51633 / 64.1 | cover glass of the disc |
| 7 | infinity | 0.008015 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.028 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The indices at the wavelength of use, 830 nm, are also printed: 1.56283, 1.56283, 1.82154 and
  1.50974 for the cover glass. The focal length and the table are for 588 nm (text (29)).
- The cover glass is surfaces 6 and 7 (text (29)). The focus lies on its rear face.
