# Tele extender behind the lens, 9 elements, 2 times, diffractive

- lens: US8223436B2/example-13
- source: US8223436B2
- example: Thirteenth Numerical Example, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -100.36
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An extender by Canon that goes between a telephoto lens and the camera and makes the focal length 2
times as long. From the patent "Rear attachment lens, imaging optical system and image pickup
apparatus". It has 9 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at a distance of -48.99 from surface 1.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.753 | 1.6 | 1.79952 / 42.2 | element 1 |
| 2 | 24.264 | 0.52 | air |  |
| 3 | 28.169 | 5.5 | 1.65412 / 39.7 | element 2 |
| 4 | -71.204 | 2.1 | air |  |
| 5 | -324.314 | 1.2 | 1.77250 / 49.6 | element 3 |
| 6 | 16.475 | 10.7 | 1.62004 / 36.3 | element 4 |
| 7 | -22.559 | 1.2 | 1.88300 / 40.8 | element 5 |
| 8 | 83.922 | 5.75 | air |  |
| 9 | 54.821 | 4.81 | 1.65412 / 39.7 | element 6 |
| 10 | -130 | 2 | 1.84666 / 23.9 | element 7, diffractive |
| 11 | 130 | 5.04 | air |  |
| 12 | -52.511 | 5.2 | 1.65412 / 39.7 | element 8 |
| 13 | -24.446 | 0.3 | air |  |
| 14 | -54.233 | 1.55 | 1.84666 / 23.9 | element 9 |
| 15 | -110.598 | 58.01865 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 10 | 1.50597E-04 | -3.3402E-07 | 1.46058E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -100.36 | mm | 0.401 | printed | lens table of Thirteenth Numerical Example in text.md |
| m | magnification |  | 2 |  | 0.007 | printed | Thirteenth Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative because the light runs towards a point behind the first surface:
  the picture made by the main lens. Its place, 48.99 mm behind surface 1, is the one that fits all
  extenders of this group. The main lens for them is US8027097B2/main-lens. It stands 20.56 mm in
  front.
- C2 to C6 count as an added optical path in mm: with that the printed focal length follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
