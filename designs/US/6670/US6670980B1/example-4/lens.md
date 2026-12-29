# Laser scanning lens for 400 nm, 2 plastic lenses, f = 150 mm, F/42

- lens: US6670980B1/example-4
- source: US6670980B1
- example: example 4, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 150.0
- f_number: 42
- half_field_deg: 36
- wavelength_um: 0.4
- reading: AI

## Description

An f-theta lens for a laser printer, by Fuji Photo Optical, for a laser of 400 nm. It has only two
plastic lenses. The first has toric surfaces with a different radius along and across the scan line;
the second is an ordinary asphere. Across the scan line the mirror facet is imaged onto the drum, so
a tilted facet does no harm. The table runs from the polygon mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser, 400 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 50.1 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 747.3, x: -119.39 | 25 | 1.5418 | plastic |
| 2 | toroid | y: -89.71, x: -22.289 | 7.09 | air | |
| 3 | sphere | -290.4 | 8 | 1.5418 | plastic, asphere |
| 4 | sphere | -293.23 | 138.0507 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 20.95929 | -2.68339E-06 | 6.866545E-10 | 4.127587E-14 | -2.32587E-17 |
| 4 | 3.32396 | -2.405935E-06 | 4.966343E-10 | 5.518449E-14 | -1.928675E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 150 | mm | 1 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 4 is printed as 293.23, without the minus sign that all other examples have.
  With 293.23 the focal length would be 314 mm, with -293.23 it is close to the printed 150 mm. So
  -293.23 is used.
- A10 of surface 3 is printed as 2.325870e-17, without the minus sign that all other examples have.
  With the plus sign the beam at 36 degrees lands at 65 mm in place of 94 mm. So -2.32587e-17 is
  used.
- The patent prints the index at the e line, 1.5263, and the Abbe number, 51.0 (with the F' and C'
  lines). The index at 400 nm, 1.5418, is calculated from them with n = A + B/wavelength^2. The real
  plastic is not named; its index can differ by about 0.003, and that changes the focal length by
  about 0.5 %.
- Stop: the patent does not print the distance of the polygon mirror. It says that the mirror facet
  and the drum are conjugate across the scan line (x). From this follows a distance of 50.1 mm in
  front of surface 1, with a magnification of -2.13 across the scan line.
- With this distance the scan is linear: at 10, 20, 30 and 36 degrees the beam lands at 26.3, 52.4,
  78.6, 95.0 mm; 150 mm times the angle gives 26.2, 52.4, 78.5 and 94.2 mm. This also proves the
  asphere terms.
- Across the scan line (x) the focal length is 46.83 mm.
- The patent does not say about which axis the arcs of the toric surfaces turn.
- The table was read by an AI from the text of the patent and traced before it was taken.
