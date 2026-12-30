# Camera lens, 7 elements, 51.75 mm, f/1.46

- lens: US5930043A/example-2
- source: US5930043A
- example: Numerical Example 2 in text.md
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

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system with refracting and
diffracting optical units, and optical instrument including the optical system". It has 7 elements
with spherical surfaces only. The focal length is 51.75 mm at f/1.46, with a half field of 22.66
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.66 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.67 | 4.23 | 1.885 / 41 | element 1 |
| 2 | 480.047 | 0.2 | air |  |
| 3 | 29.134 | 4.23 | 1.885 / 41 | element 2 |
| 4 | 45.244 | 1.1 | air |  |
| 5 | 74.108 | 3.11 | 1.66807 / 30.5 | element 3 |
| 6 | 21.843 | 9.74 | air |  |
| 7 | infinity | 2.01 | air | stop |
| 8 | 359.627 | 1.99 | 1.51633 / 64.2 | element 4 |
| 9 | infinity | 3.59 | air | diffractive |
| 10 | -22.913 | 4.99 | 1.79135 / 24.7 | element 5 |
| 11 | 873.41 | 1.07 | air |  |
| 12 | -115.861 | 4.56 | 1.885 / 41 | element 6 |
| 13 | -32.528 | 0.15 | air |  |
| 14 | 129.604 | 4.85 | 1.87793 / 41.4 | element 7 |
| 15 | -49.846 | 37.49941 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 9 | -5.0835E-04 | 1.3284E-06 | -3.8661E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.75 | mm | 0.207 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The refractive power of the diffracting surface, -2 C2, agrees with the printed Pd = 0.0010167.
- The table was read by an AI from the text of the patent and traced before it was taken.
