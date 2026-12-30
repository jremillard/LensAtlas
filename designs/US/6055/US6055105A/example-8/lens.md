# Zoom lens, 2 elements, 3.8 to 4.5 mm, f/2.8 to 2.9

- lens: US6055105A/example-8
- source: US6055105A
- example: Example 8 in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.8 to 4.5
- f_number: 2.8 to 2.9
- half_field_deg: 33.3 to 26.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Optical system with grating
element and imaging device using the same". It has 2 elements and 3 aspheric surfaces. The focal
length is 3.8 to 4.5 mm at f/2.8 to 2.9, with a half field of 33.3 to 26.65 degrees. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 |
|---|---|---|---|---|---|
| 1 | 3.8 | 2.8 | 33.3 | 3.9 | 2.62825 |
| 2 | 4.5 | 2.9 | 26.65 | 2.77 | 3.062742 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15 | 1.2 | 1.52538 / 56.66 | element 1, asphere |
| 2 | 2.762 | d2 | air |  |
| 3 | 2.96 | 3.5 | 1.52538 / 56.66 | element 2, asphere |
| 4 | -5.96588 | 1 | air | diffractive, asphere |
| 5 | infinity | 1.8 | 1.51633 / 64.1 | plate |
| 6 | infinity | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.63938E-03 | 4.30575E-04 | -4.02597E-05 |
| 3 | -2.70774 | 1.14893E-02 | -7.02693E-05 | 0 |
| 4 | 0 | 1.27486E-02 | 8.73036E-04 | 2.92723E-04 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -0.0099055 | -0.00079633 | -0.00038683 | 9.3896E-05 | -3.0379E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.0152 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 4.5 | mm | 0.018 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the glass of the first lens is 1.525380 / 56.66, the patent text has 1.588066
  / 62.35. With it the focal lengths are 3.800 and 4.500, as printed; before they were 1 % off, one
  too short and one too long.
- The head of the example prints the focal length as ".8-4.5"; the table below it has 3.8.
- The patent describes the grating as a layer with the index 5877 and the Abbe number -3.45 between
  two nearly equal surfaces. Here it is one surface with the optical path that this layer gives. The
  printed radii differ only in the last digits, so the power of the grating is known only to one or
  two digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Stop: the text does not name one. With the stop at the front of the second lens the light spots stay
  small up to 0.7 of the field; with the stop at surface 1 the rays of the field miss the second lens.
