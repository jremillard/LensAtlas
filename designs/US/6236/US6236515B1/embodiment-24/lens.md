# Zoom lens for compact cameras, 5 elements, 22.9 to 85 mm, f/6 to 11.6

- lens: US6236515B1/embodiment-24
- source: US6236515B1
- example: Embodiment 24, in text.md
- type: zoom lens for compact cameras
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.9 to 85
- f_number: 6 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 22.9 to 85 mm at f/6 to 11.6. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 + C10 r^10 +
  C12 r^12 in mm at the design wavelength of 587.6 nm, first order. At another wavelength λ the path
  is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 22.9 | 6 | 0.1 | 2.836 | 8.086 | 7.141268 |
| 2 | 42.9 | 8.4 | 1.086 | 6.782 | 4.14 | 22.81988 |
| 3 | 85 | 11.6 | 2.5 | 9.322 | 1.6 | 56.01818 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.069 | 1 | 1.84666 / 23.83 | element 1 |
| 2 | -107.39 | d2 | air |  |
| 3 | 9.266 | 2.085 | 1.48749 / 70.44 | element 2 |
| 4 | 19.222 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | -1010.611 | 1.05 | 1.522 / 52.2 | element 3, asphere |
| 7 | 19.972 | 1.5 | air | asphere |
| 8 | -33.534 | 2.243 | 1.6779 / 55.52 | element 4 |
| 9 | -6.728 | d9 | air |  |
| 10 | -13.557 | 0.95 | 1.76743 / 49.48 | element 5, diffractive, asphere |
| 11 | 42 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -1.9994E-03 | -1.6995E-04 | 2.8941E-05 | -3.1516E-06 | 1.3031E-07 | 0 | 0 |
| 7 | 0 | -8.6073E-04 | -1.3114E-04 | 2.5614E-05 | -2.5964E-06 | 1.0592E-07 | 0 | 0 |
| 10 | -14.5569 | -5.9404E-04 | 6.2519E-06 | 7.1458E-09 | -4.7607E-10 | 1.218E-10 | -9.6635E-13 | 3.1711E-15 |
| 11 | 0 | -2.0972E-04 | -3.0902E-06 | 2.8885E-07 | -8.1181E-09 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 10 | 0.000365392 | -4.79462E-05 | 2.16423E-06 | 5.75454E-08 | 9.2664E-10 | 6.62751E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.9 | mm | 0.0916 | printed | Embodiment 24, in text.md |
| f_2 | focal length | position 2 | 42.9 | mm | 0.172 | printed | Embodiment 24, in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | Embodiment 24, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Doubtful values:** A4 of surface 11 (printed -0.20972E-03). The picture of the last position is
  sharper without this term; the number is as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
