# Projector zoom lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9

- lens: US6075653A/lens-table-5
- source: US6075653A
- example: Embodiment 5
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

| position | object distance | focal length | F-number | d6 | d12 | d17 | bf |
|---|---|---|---|---|---|---|---|
| 1 | 2400 | 48.1 | 2.3 | 13.074 | 4.003 | 12.477 | 17.30963 |
| 2 | 2400 | 60 | 2.6 | 6.869 | 12.354 | 10.332 | 17.62699 |
| 3 | 2400 | 72 | 2.9 | 2.4 | 22.619 | 4.535 | 17.23907 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.38 | 4.8 | 1.7552 / 27.53 | element 1 |
| 2 | -284.402 | 0.2 | air |  |
| 3 | 60.627 | 2 | 1.48749 / 70.44 | element 2 |
| 4 | 23.012 | 9.9 | air |  |
| 5 | -34.395 | 2 | 1.65844 / 50.85 | element 3 |
| 6 | 319.003 | d6 | air |  |
| 7 | 68.818 | 9.3 | 1.717 / 47.98 | element 4 |
| 8 | -24 | 3.5 | 1.84666 / 23.78 | element 5 |
| 9 | -57.974 | 2.3 | air |  |
| 10 | 78.554 | 4.9 | 1.7859 / 43.93 | element 6 |
| 11 | -137.438 | 0.2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -215.319 | 5.6 | 1.84666 / 23.78 | element 7 |
| 14 | -31.574 | 2 | 1.60342 / 38.01 | element 8 |
| 15 | 151.399 | 6.4 | air |  |
| 16 | -30.221 | 2 | 1.58144 / 40.89 | element 9 |
| 17 | -177.271 | d17 | air |  |
| 18 | -71.205 | 2 | 1.84666 / 23.78 | element 10 |
| 19 | 42.078 | 10.9 | 1.48749 / 70.44 | element 11 |
| 20 | -51.061 | 2.9 | air |  |
| 21 | 232.565 | 4.6 | 1.62041 / 60.34 | element 12 |
| 22 | -422.88 | 0.2 | air |  |
| 23 | 82.043 | 12 | 1.72342 / 37.99 | element 13 |
| 24 | -76.183 | 0 | air | asphere |
| 25 | infinity | 44 | 1.5168 / 64.2 | prism |
| 26 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | 0 | 1.439E-06 | -6.687E-10 | 5.434E-13 | -2.383E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.1 | mm | 0.25 | printed | lens data of embodiment 5 |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens data of embodiment 5 |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | lens data of embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the text says that the picture is 2.4 m from the front end of the lens in all
  embodiments.
- The table prints no distance between the lens and the prism behind it. It is set to 0. The focal
  length does not depend on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
