# Converter lens, 16 elements, 413.22 mm, f/4.13

- lens: US6124981A/embodiment-8
- source: US6124981A
- example: Numerical Embodiment 8 in text.md
- type: converter lens
- elements: 16
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 413.22
- f_number: 4.13
- wavelength_um: 0.5876
- reading: AI

## Description

A converter lens by Canon Kabushiki Kaisha from the patent "Attachment lens having diffraction
surface". It has 16 elements with spherical surfaces only. The focal length is 413.22 mm at f/4.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.51633 / 64.2 | element 1 |
| 2 | infinity | 1 | air |  |
| 3 | 131.303 | 15.5 | 1.43387 / 95.1 | element 2 |
| 4 | -472.659 | 0.69 | air |  |
| 5 | 109.103 | 18.23 | 1.497 / 81.6 | element 3 |
| 6 | -450.65 | 3.45 | air |  |
| 7 | -345.086 | 5.55 | 1.72047 / 34.7 | element 4 |
| 8 | 274.876 | 31.3 | air |  |
| 9 | 47.161 | 6.1 | 1.58913 / 61.2 | element 5 |
| 10 | 41.324 | 17.08 | air |  |
| 11 | -214.529 | 6 | 1.80518 / 25.4 | element 6 |
| 12 | -72.608 | 2.5 | 1.6134 / 43.8 | element 7 |
| 13 | 84.898 | 33.2 | air |  |
| 14 | 172.436 | 2.5 | 1.6968 / 55.5 | element 8 |
| 15 | 55.38 | 8 | 1.618 / 63.4 | element 9 |
| 16 | -280.316 | 3 | air |  |
| 17 | infinity | 33.5 | air | stop |
| 18 | infinity | 2 | 1.51633 / 64.2 | element 10 |
| 19 | infinity | 28.41 | air |  |
| 20 | 183.395 | 1.8 | 1.87422 / 41.7 | element 11, diffractive |
| 21 | 23.19 | 6.57 | 1.69211 / 29 | element 12 |
| 22 | -107.513 | 8.76 | air |  |
| 23 | -28.533 | 4.76 | 1.56794 / 41.7 | element 13 |
| 24 | -27.199 | 0.15 | air |  |
| 25 | -68.52 | 1.8 | 1.86411 / 28.1 | element 14 |
| 26 | 57.23 | 0.15 | air |  |
| 27 | 43.236 | 5.18 | 1.48784 / 69.8 | element 15 |
| 28 | -142.13 | 0.15 | air |  |
| 29 | infinity | 0.8 | 1.45867 / 67.9 | element 16, diffractive |
| 30 | infinity | 40.5823 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 20 | -0.000318 | -3.4465E-07 | 7.9741E-10 |
| 29 | 0.00065269 | 2.0727E-07 | -2.0294E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 413.22 | mm | 1.65 | printed | Numerical Embodiment 8 in text.md |
| f_a | focal length of the attachment, surfaces 20 to 30 |  | -118.71839 | mm | 0.95 | printed | Numerical Embodiment 8 in text.md |
| f_m | focal length of the master lens, surfaces 1 to 19 |  | 293.27 | mm | 1.2 | printed | Numerical Embodiment of Master Lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 19 are the master lens of the patent (its own file: ../master-lens/lens.md), a
  photographic lens of 293.27 mm at f/2.93. The attachment sits behind it, 28.41 mm after surface
  19, and begins with surface 20.
- The focal length and F-number of the whole are calculated: those of the master lens times the
  printed magnification, 1.409.
- The patent gives the phase as 2 pi / (m lambda0) (C1 h^2 + C2 h^4 + C3 h^6). C1, C2 and C3 are C2,
  C4 and C6 here. The power -2 C1 agrees with the value phi_D printed in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
