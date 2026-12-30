# Scanner lens with an anamorphic element, 29 mm, f/6

- lens: US8848270B2/embodiment-2
- source: US8848270B2
- example: Embodiment 2, Table 2, in text.md
- type: scanner lens
- elements: 4
- surfaces: sphere, freeform XY polynomial
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 29
- f_number: 6
- half_field_deg: 27.7
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Canon that images a line of an original on a line sensor. The fourth lens has two freeform
faces whose terms across the line change along the line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².

## System

- Object at a distance of 288.898 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.7 degrees.
- Image plane: at the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 9.944 | 3.35 | 1.603 / 60.6 | element 1 |
| 2 | sphere | 83.396 | 1.13 | air |  |
| 3 | sphere | infinity | 0.42 | air | stop |
| 4 | sphere | -25.733 | 0.81 | 1.640 / 34.5 | element 2 |
| 5 | sphere | 10.432 | 0.53 | air |  |
| 6 | sphere | 33.208 | 4.38 | 1.772 / 49.6 | element 3 |
| 7 | sphere | -20.734 | 4.93 | air |  |
| 8 | XY polynomial | infinity | 2.3 | 1.53 / 55.8 | element 4 |
| 9 | XY polynomial | infinity | 19.8835 | air | to the image |

Materials are index / Abbe number.

| term | surface 8 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^0 y^2 | -2.92E-02 | -3.12E-02 |
| x^2 y^0 | -2.92E-02 | -3.12E-02 |
| x^0 y^4 | -1.31E-04 | -1.08E-04 |
| x^2 y^2 | 3.18E-06 | 7.65E-05 |
| x^4 y^0 | -1.31E-04 | -1.08E-04 |
| x^0 y^6 | -1.85E-06 | -1.24E-06 |
| x^2 y^4 | 2.40E-06 | -4.03E-06 |
| x^4 y^2 | 4.37E-06 | 9.33E-06 |
| x^6 y^0 | -1.85E-06 | -1.24E-06 |
| x^0 y^8 | -1.06E-08 | -1.10E-08 |
| x^2 y^6 | -1.67E-07 | 1.84E-07 |
| x^4 y^4 | -1.87E-06 | -1.98E-06 |
| x^8 y^0 | -1.06E-08 | -1.10E-08 |
| x^0 y^10 | 6.63E-10 | 1.60E-10 |
| x^2 y^8 | -1.29E-08 | -1.16E-08 |
| x^4 y^6 | 6.30E-08 | 5.63E-08 |
| x^10 y^0 | 6.63E-10 | 1.60E-10 |
| x^2 y^10 | 3.23E-10 | 1.37E-10 |
| x^4 y^8 | -5.53E-10 | -5.09E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29 | mm | 0.116 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification 0.11 but no distances to the original and to the sensor. The
  object distance is worked out from the magnification, and the space behind the last lens from the
  paraxial image.
- The glass plates C1 (original glass, 3.9 mm) and C2 (cover glass of the sensor, 0.55 mm) are left
  out, because their places are not given in the text.
- The terms of surfaces 8 and 9 are placed in the columns so that the terms in y and in z alone
  agree, as the table shows them. x of this file is z of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
