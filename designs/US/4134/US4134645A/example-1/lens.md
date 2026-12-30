# Telephoto lens, 5 elements, 100 mm, f/2.8

- lens: US4134645A/example-1
- source: US4134645A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 10.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Miniaturized telephoto
camera lens". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8,
with a half field of 10.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.98 | 4.86 | 1.51821 / 65 | element 1 |
| 2 | 145.48 | 3.19 | air |  |
| 3 | -112.72 | 1.68 | 1.80518 / 25.4 | element 2 |
| 4 | 209.73 | 0.08 | air |  |
| 5 | 30.94 | 5.81 | 1.55963 / 61.2 | element 3 |
| 6 | 134.14 | 28.84 | air |  |
| 7 | 30.61 | 2.88 | 1.80518 / 25.4 | element 4 |
| 8 | 53.39 | 4.86 | air |  |
| 9 | -20.54 | 1.26 | 1.8061 / 40.9 | element 5 |
| 10 | -56.03 | 35.52 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 35.52 | mm | 0.05 | printed | Example 1 in text.md |
| f_a | focal length of the group of lenses 1 to 3 | surfaces 1 to 6 | 77.97 | mm | 0.05 | printed | F_1.2.3 in text.md |
| f_b | focal length of the group of lenses 1 to 4 | surfaces 1 to 8 | 52.73 | mm | 0.05 | printed | F_1.2.3.4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 8 is printed as 53.93, also in the claim. Used: 53.39 (two digits changed places). With it
  the focal length of the first four lenses is 52.73 as printed (52.54 with the printed radius), the
  focal length 99.98 instead of 99.23 and the image distance 35.51 (printed 35.52) instead of 35.21.
- The patent does not say where the diaphragm is.
- The table was read by an AI from the text of the patent and traced before it was taken.
