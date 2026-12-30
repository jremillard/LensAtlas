# Telephoto lens with a diffractive surface, 9 elements, 292.5 mm, f/2.91

- lens: US6268969B1/example-6
- source: US6268969B1
- example: Example 6, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.5
- f_number: 2.91
- half_field_deg: 4.23
- wavelength_um: 0.5876
- reading: AI

## Description

A long telephoto lens by Canon. A ring pattern on the back of a flat plate in front bends the light
by diffraction and corrects the colors, so that no fluorite is needed. 9 elements, all surfaces
spherical. The last plate is a filter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ
  in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.51633 / 64.1 | element 1 |
| 2 | infinity | 1 | air | diffractive |
| 3 | 119.545 | 16.5 | 1.51148 / 67.9 | element 2 |
| 4 | -737.74 | 1.96 | air |  |
| 5 | 104.417 | 14.75 | 1.48700 / 70.4 | element 3 |
| 6 | -717.698 | 1.89 | air |  |
| 7 | -498.38 | 4.5 | 1.84276 / 33.1 | element 4 |
| 8 | 272.75 | 32.11 | air |  |
| 9 | 57.112 | 5 | 1.61594 / 52.3 | element 5 |
| 10 | 46.182 | 14.81 | air |  |
| 11 | -368.144 | 5.3 | 1.85283 / 23.9 | element 6 |
| 12 | -112.781 | 3.2 | 1.59518 / 45.1 | element 7 |
| 13 | 82.135 | 31.19 | air |  |
| 14 | 555.034 | 2.5 | 1.54830 / 46.2 | element 8 |
| 15 | 92.937 | 5.7 | 1.66817 / 56.2 | element 9 |
| 16 | -305.554 | 3 | air |  |
| 17 | infinity | 33.5 | air | stop |
| 18 | infinity | 2 | 1.51633 / 64.2 | filter or cover plate |
| 19 | infinity | 85.0918 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -3.6388E-05 | 2.026E-09 | -2.733E-13 | 3.8783E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.5 | mm | 1.17 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the diffractive surface (C2 = -3.6388E-05) the calculated focal length is 292.50 mm; without
  it the lens would be much longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
