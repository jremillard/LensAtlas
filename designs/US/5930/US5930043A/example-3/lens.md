# Camera lens, 7 elements, 51.75 mm, f/1.46

- lens: US5930043A/example-3
- source: US5930043A
- example: Numerical Example 3 in text.md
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.66 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.531 | 4.2 | 1.804 / 46.6 | element 1 |
| 2 | 675.667 | 1.23 | air |  |
| 3 | 29.606 | 3.85 | 1.83481 / 42.7 | element 2 |
| 4 | 48.153 | 3.12 | air |  |
| 5 | 81.046 | 2.1 | 1.64769 / 33.8 | element 3 |
| 6 | 22.987 | 5.1 | air |  |
| 7 | infinity | 1.8 | 1.51633 / 64.2 | element 4 |
| 8 | infinity | 1.25 | air | diffractive |
| 9 | infinity | 6.13 | air | stop |
| 10 | -22.247 | 3.13 | 1.76182 / 26.5 | element 5 |
| 11 | 926.894 | 0.97 | air |  |
| 12 | -115.227 | 5.46 | 1.883 / 40.8 | element 6 |
| 13 | -30.728 | 0.15 | air |  |
| 14 | 96.45 | 4.9 | 1.804 / 46.6 | element 7 |
| 15 | -52.498 | 37.50504 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | -5.7211E-04 | 1.4279E-06 | -4.0203E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.75 | mm | 0.207 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The refractive power of the diffracting surface, -2 C2, agrees with the printed Pd = 0.0011442.
- The table was read by an AI from the text of the patent and traced before it was taken.
