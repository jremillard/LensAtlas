# Camera lens with a diffractive plane, 7 elements, 51.75 mm, f/1.46

- lens: US5930043A/example-4
- source: US5930043A
- example: Numerical Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.75
- f_number: 1.46
- half_field_deg: 22.66
- wavelength_um: 0.5876
- reading: AI

## Description

A fast standard lens for a 35 mm reflex camera by Canon. Next to the stop it has a thin plate with
diffractive grooves, which correct color and spherical aberration. It has 7 glass elements with the
plate. This is numerical example 4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.66 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.399 | 4.19 | 1.87276 / 32.4 | element 1 |
| 2 | 267.181 | 3.99 | air |  |
| 3 | 25.901 | 3.97 | 1.88500 / 41.0 | element 2 |
| 4 | 37.242 | 1.47 | air |  |
| 5 | 67.547 | 2.1 | 1.77108 / 25.3 | element 3 |
| 6 | 21.07 | 5.51 | air |  |
| 7 | 157.333 | 1.8 | 1.51633 / 64.2 | element 4 |
| 8 | infinity | 1.25 | air | flat face, diffractive |
| 9 | infinity | 6.89 | air | stop |
| 10 | -19.999 | 2.1 | 1.76043 / 25.7 | element 5 |
| 11 | -343.282 | 1.01 | air |  |
| 12 | -83.139 | 4.76 | 1.88500 / 41.0 | element 6 |
| 13 | -28.339 | 0.15 | air |  |
| 14 | 178.251 | 4.9 | 1.88500 / 41.0 | element 7 |
| 15 | -43.618 | 37.5007 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | -4.763E-04 | 1.3915E-06 | -4.5654E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.75 | mm | 0.207 | printed | lens table of Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 2: the patent prints the radius 167.181. Here 267.181 is used: only with it the focal
  length is the printed 51.75 (167.181 gives 53.17) and the focus lies 37.50 mm behind the lens, as
  in the other three examples (37.52, 37.50, 37.51).
- Even so the picture away from the axis is about twice as blurred as in the other examples, so a
  term of the diffractive plane may hold another misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
