# Wide-angle camera lens with a diffractive surface, 1.9 mm, f/2.8

- lens: US8441728B2/table-1
- source: US8441728B2
- example: The preferred embodiment (Table 1), in text.md
- type: camera lens, wide angle
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.9004
- f_number: 2.8
- half_field_deg: 75
- wavelength_um: 0.538
- reading: AI

## Description

A very wide camera lens by Panasonic with two elements. The second one is plastic and has a
diffractive relief on its rear face under a thin protective layer. The relief takes away the color
error of the lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number. The diffractive surface
  is given for 538 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.538 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.35704 | 0.519999 | 1.7725 / 49.62 | element 1 |
| 2 | 1.686732 | 3.29229 | air |  |
| 3 | infinity | 0.241345 | air | stop |
| 4 | 2.655821 | 2.047438 | 1.585 / 27.9 | element 2, asphere |
| 5 | -4.63202 | 1.010682 | air | diffractive, asphere |
| 6 | infinity | 0.440999 | 1.5168 / 64.17 | cover glass |
| 7 | infinity | 2.845853 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.796834 | -6.70146E-03 | 3.80988E-02 | -3.64111E-02 | 1.3284E-02 |
| 5 | 3.749992 | 6.70042E-02 | -7.58092E-02 | 6.21387E-02 | -1.52972E-02 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 5 | -2.56517E-02 | -2.52208E-02 | 4.97239E-02 | -3.76587E-02 | 9.6582E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9004 | mm | 0.04 | printed | lens table of Table 1 |
| bf | paraxial image distance from the last surface |  | 2.845853 | mm | 0.084 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length (1.9004 mm) and image distance (2.8459 mm) belong to 538 nm. With the
  indices of the glasses at that wavelength (1.7766, 1.5915 and 1.5189) the table gives 1.9000 and
  2.8447 mm. With the indices of the d line, as in this table, it gives 1.931 and 2.911 mm.
- The sign of the phase terms follows from the focal length: with the other sign it would be 3.4 mm.
- D of surface 5 is printed as "-0152972". It is read as -0.0152972.
- The term of the power 12 is printed as 5.8E-16 for both surfaces. That is zero for this lens and
  is left out.
- The cover glass is BK7.
- The thin protective layer on the relief is not in the table.
- The focal length of the table is 1.931 mm, the patent prints 1.9 mm: see the note on the
  wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
