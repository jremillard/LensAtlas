# Telephoto lens with attachment, 11 elements, 800 mm, f/10.4

- lens: US4253736A/embodiment-i-with-attachment
- source: US4253736A
- example: Embodiment I, combination lens system, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 800
- f_number: 10.4
- half_field_deg: 1.55
- wavelength_um: 0.5876
- reading: AI

## Description

The telephoto lens of embodiment-i by Canon with an attachment between it and the film. The attachment
doubles the focal length from 400 to 800 mm. A space inside the telephoto lens becomes shorter for it,
so that the picture falls behind the attachment. 11 elements with spherical surfaces only, f/10.4, half
field 1.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 40.365 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.62 | 14.2 | 1.43387 / 95.1 | element 1 |
| 2 | -142.9 | 12.48 | air |  |
| 3 | -117.79 | 5 | 1.7859 / 44.1 | element 2 |
| 4 | -909.15 | 0.5 | air |  |
| 5 | 162.63 | 12.2 | 1.48749 / 70.1 | element 3 |
| 6 | -231.47 | 80.73 | air |  |
| 7 | 34.23 | 5 | 1.58913 / 61.1 | element 4 |
| 8 | 31.03 | 10 | air |  |
| 9 | 147.8 | 2.2 | 1.76182 / 26.6 | element 5 |
| 10 | 399.96 | 3.3 | 1.713 / 53.9 | element 6 |
| 11 | 76.94 | 141.51 | air |  |
| 12 | 36.41 | 1 | 1.713 / 53.9 | element 7, attachment |
| 13 | 18.69 | 1.3 | air |  |
| 14 | 34.68 | 5.55 | 1.5927 / 35.3 | element 8, attachment |
| 15 | -31.67 | 1.82 | air |  |
| 16 | -28.63 | 1 | 1.7859 / 44.1 | element 9, attachment |
| 17 | 81.63 | 9.09 | air |  |
| 18 | 115.07 | 8.7 | 1.50137 / 56.4 | element 10, attachment |
| 19 | -22.67 | 0.15 | air |  |
| 20 | -58.78 | 1.2 | 1.72342 / 38 | element 11, attachment |
| 21 | 173.41 | 90.578279 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 800 | mm | 3.2 | printed | Combination lens system of Embodiment I in text.md |
| bf | paraxial image behind the last surface |  | 90.58 | mm | 0.36 | printed | printed as D11 of Embodiment I in text.md |

## Printed but not compared

- All plots and the aberration sums of the tables 3 and 4. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Correction: D11 is printed as 90.58. That is the distance of the film behind the last surface. Used here:
  141.51. With it the focal length is 799.8 mm instead of 1894 mm, and the third-order aberrations of
  all ten surfaces of the attachment become those of TABLE 3.
- The Abbe number of element 10 is printed as 5.4. Embodiment II has 56.4 for the same glass.
- The diaphragm lies between the front group (surfaces 1 to 6) and the rear group (text and FIG. 4).
  The place within this space is not printed, the middle is used.
