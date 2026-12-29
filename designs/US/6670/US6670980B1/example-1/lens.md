# Laser scanning lens for 780 nm, 2 plastic lenses, f = 150 mm, F/42

- lens: US6670980B1/example-1
- source: US6670980B1
- example: example 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 150.0
- f_number: 42
- half_field_deg: 36
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Fuji Photo Optical, for a laser of 780 nm. It has only two
plastic lenses. The first has toric surfaces with a different radius along and across the scan line;
the second is an ordinary asphere. Across the scan line the mirror facet is imaged onto the drum, so
a tilted facet does no harm. The table runs from the polygon mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser, 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 50.9 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 435.85, x: -130.89 | 25 | 1.51715 | plastic |
| 2 | toroid | y: -89.158, x: -21.552 | 10.7 | air | |
| 3 | sphere | -468.42 | 8 | 1.51715 | plastic, asphere |
| 4 | sphere | -591.35 | 131.9524 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 56.3753 | -3.018566E-06 | 7.272536E-10 | 4.774921E-14 | -2.333778E-17 |
| 4 | 21.17244 | -2.697782E-06 | 5.634564E-10 | 5.249469E-14 | -1.8324E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 150 | mm | 1 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index at the e line, 1.5263, and the Abbe number, 51.0 (with the F' and C'
  lines). The index at 780 nm, 1.51715, is calculated from them with n = A + B/wavelength^2. The
  real plastic is not named; its index can differ by about 0.003, and that changes the focal length
  by about 0.5 %.
- Stop: the patent does not print the distance of the polygon mirror. It says that the mirror facet
  and the drum are conjugate across the scan line (x). From this follows a distance of 50.9 mm in
  front of surface 1, with a magnification of -2.09 across the scan line.
- With this distance the scan is linear: at 10, 20, 30 and 36 degrees the beam lands at 26.3, 52.2,
  78.3, 94.5 mm; 150 mm times the angle gives 26.2, 52.4, 78.5 and 94.2 mm. This also proves the
  asphere terms.
- Across the scan line (x) the focal length is 46.90 mm.
- The patent does not say about which axis the arcs of the toric surfaces turn.
- The table was read by an AI from the text of the patent and traced before it was taken.
