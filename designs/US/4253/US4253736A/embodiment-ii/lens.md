# Converter lens, 5 elements, 400 mm, f/4.5

- lens: US4253736A/embodiment-ii
- source: US4253736A
- example: Embodiment II, in text.md
- type: converter lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 400
- f_number: 4.5
- half_field_deg: 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A converter lens by Canon Kabushiki Kaisha from the patent "Combination lens system with attachment
lens". It has 5 elements with spherical surfaces only. The focal length is 400 mm at f/4.5, with a
half field of 3.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 269.35 | 15 | 1.43387 / 95.1 | element 1 |
| 2 | -167.16 | 0.57 | air |  |
| 3 | -175.34 | 5 | 1.8061 / 40.9 | element 2 |
| 4 | -582.43 | 0.5 | air |  |
| 5 | 221.05 | 11 | 1.48749 / 70.1 | element 3 |
| 6 | -1181.46 | 170.66 | air |  |
| 7 | 78.47 | 4 | 1.70154 / 41.1 | element 4 |
| 8 | 612.19 | 2.5 | 1.713 / 53.9 | element 5 |
| 9 | 54.91 | 129.093681 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 400 | mm | 1.6 | printed | lens table of Embodiment II in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Correction: r2 is printed as -165.16. Used here: -167.16. With it the focal length is 399.98 mm
  instead of 391.9 mm, and the Petzval term of surface 2 becomes the printed 0.724 (TABLE 4) instead
  of 0.733.
- Left out: the lens with the attachment (800 mm). With the printed spaces its focal length does not
  come out; the misprinted space was not found.
