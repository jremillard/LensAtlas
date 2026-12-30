# Projector zoom lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9

- lens: US6075653A/lens-table-8
- source: US6075653A
- example: Embodiment 8
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 48.1 to 72
- f_number: 2.3 to 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a liquid crystal projector with a color-mixing prism, by Nittoh Kogaku. The light
runs from the screen to the panel in this table. Four groups: negative, positive, negative,
positive; the first stays in place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | d6 | d12 | d15 | d17 | bf |
|---|---|---|---|---|---|---|---|---|
| 1 | 2400 | 48.1 | 2.3 | 13.385 | 5.196 | 19.985 | 3.105 | 17.453 |
| 2 | 2400 | 60 | 2.6 | 6.889 | 9.425 | 16.111 | 9.247 | 17.52596 |
| 3 | 2400 | 72 | 2.9 | 2.4 | 15.039 | 11.693 | 12.539 | 17.55995 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 636.0449 | 4.9 | 1.74077 / 27.76 | element 1 |
| 2 | -100.693 | 0.2 | air |  |
| 3 | 231.901 | 2 | 1.48749 / 70.44 | element 2 |
| 4 | 27.025 | 11.1 | air |  |
| 5 | -27.333 | 2 | 1.48749 / 70.44 | element 3 |
| 6 | -402.134 | d6 | air |  |
| 7 | 108.628 | 5.4 | 1.72916 / 54.67 | element 4 |
| 8 | -66.366 | 0.2 | air |  |
| 9 | 52.332 | 8.9 | 1.72916 / 54.67 | element 5 |
| 10 | -29.9 | 2 | 1.80518 / 25.46 | element 6 |
| 11 | -105.002 | 0.2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -50.685 | 4.1 | 1.84666 / 23.78 | element 7 |
| 14 | -27.855 | 2 | 1.56883 / 56.04 | element 8 |
| 15 | 51.769 | d15 | air |  |
| 16 | -362.738 | 4.5 | 1.60311 / 60.69 | element 9 |
| 17 | -50.636 | d17 | air | asphere |
| 18 | -33.48557 | 2 | 1.84666 / 23.78 | element 10 |
| 19 | 49.881 | 9.1 | 1.62041 / 60.34 | element 11 |
| 20 | -88.841 | 0.4 | air |  |
| 21 | -616.017 | 5.9 | 1.62041 / 60.34 | element 12 |
| 22 | -76.275 | 0.2 | air |  |
| 23 | 174.825 | 10.5 | 1.80518 / 25.46 | element 13 |
| 24 | -63.172 | 0 | air |  |
| 25 | infinity | 44 | 1.5168 / 64.2 | prism |
| 26 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 3.571E-06 | 3.179E-09 | 6.193E-12 | -6.492E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.1 | mm | 0.25 | printed | lens data of embodiment 8 |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens data of embodiment 8 |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | lens data of embodiment 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the text says that the picture is 2.4 m from the front end of the lens in all
  embodiments.
- The table prints no distance between the lens and the prism behind it. It is set to 0. The focal
  length does not depend on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
