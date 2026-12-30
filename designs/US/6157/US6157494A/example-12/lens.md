# Zoom lens with fine grooves, 9 elements, 5.05 to 50 mm, f/2.8 to 3.5

- lens: US6157494A/example-12
- source: US6157494A
- example: Example 12, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 50
- f_number: 2.8 to 3.5
- half_field_deg: 31.2 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a small video or digital still camera. Four groups: the first and the
stop stand still, the second, negative one moves toward the image and does most of the zooming, the
third and the fourth move as well. 9 elements. Fine grooves on the rear face of a lens of the third
group correct the color errors, so few lenses are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ /
  0.5876 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2.8 | 31.2 | 0.8 | 24.91 | 5.426 | 1.824 | 6.271 | 1.0001 |
| 2 | 17 | 3.2 | 10.2 | 16.004 | 9.606 | 3.579 | 1.725 | 8.267 | 1.0005 |
| 3 | 50 | 3.5 | 3.5 | 24.852 | 0.958 | 0.842 | 6.491 | 6.138 | 1.0003 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.881 | 1 | 1.76182 / 26.52 | element 1 |
| 2 | 28.683 | 6.68 | 1.48749 / 70.23 | element 2 |
| 3 | -1215.929 | 0.15 | air |  |
| 4 | 27.007 | 4.9 | 1.65160 / 58.55 | element 3 |
| 5 | 88.499 | d5 | air |  |
| 6 | 40.818 | 0.8 | 1.77250 / 49.60 | element 4 |
| 7 | 7.678 | 5.87 | air |  |
| 8 | -27.687 | 0.8 | 1.48749 / 70.23 | element 5 |
| 9 | 9.716 | 2.9 | 1.76182 / 26.52 | element 6 |
| 10 | 31.866 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 6.154 | 2.58 | 1.58913 / 61.14 | element 7, asphere |
| 13 | -105.672 | 0.3 | air |  |
| 14 | 9.686 | 0.83 | 1.76182 / 26.52 | element 8 |
| 15 | 4.955 | d15 | air |  |
| 16 | 12.122 | 3 | 1.58913 / 61.14 | element 9 |
| 17 | 191.303222 | d17 | air | grooves on the rear face of element 9, asphere, diffractive |
| 18 | infinity | 3.7 | 1.51633 / 64.14 | filter plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -3.6327E-04 | -6.9614E-06 | -9.6651E-08 | -3.6965E-09 |
| 17 | 0 | -3.19E-08 | 1.5938E-09 | 2.7754E-10 | 7.7833E-12 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 17 | -2.03647E-03 | 6.26063E-05 | -3.8389E-06 | 2.4444E-07 | -1.31788E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.01 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.034 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.1 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 17 and 18 (ultra-high index method). The small difference
  between the two faces, times 1000, is the optical path. It is given here as a diffractive surface:
  C2 = 1000 (c18 - c17) / 2 with c = 1/radius, and the higher terms in the same way, each face with
  its own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it
  are one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 245.52 mm; the
  patent prints 245.523 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.000 and 1.000 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 8 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
