# Laser scanning lens for 450 nm, 2 plastic lenses, f = 150 mm, F/42

- lens: US6670980B1/example-3
- source: US6670980B1
- example: example 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 150.0
- f_number: 42
- half_field_deg: 36
- wavelength_um: 0.45
- reading: AI

## Description

An f-theta lens for a laser printer, by Fuji Photo Optical, for a laser of 450 nm. It has only two
plastic lenses. The first has toric surfaces with a different radius along and across the scan line;
the second is an ordinary asphere. Across the scan line the mirror facet is imaged onto the drum, so
a tilted facet does no harm. The table runs from the polygon mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser, 450 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 50.3 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 671.28, x: -121.38 | 25 | 1.53478 | plastic |
| 2 | toroid | y: -89.44, x: -22.105 | 6.95 | air | |
| 3 | sphere | -292.97 | 8 | 1.53478 | plastic, asphere |
| 4 | sphere | -295.85 | 137.8381 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 21.33275 | -2.705206E-06 | 6.910736E-10 | 4.157222E-14 | -2.316367E-17 |
| 4 | 4.17327 | -2.419084E-06 | 5.007355E-10 | 5.590693E-14 | -1.931059E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 150 | mm | 1 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index at the e line, 1.5263, and the Abbe number, 51.0 (with the F' and C'
  lines). The index at 450 nm, 1.53478, is calculated from them with n = A + B/wavelength^2. The
  real plastic is not named; its index can differ by about 0.003, and that changes the focal length
  by about 0.5 %.
- Stop: the patent does not print the distance of the polygon mirror. It says that the mirror facet
  and the drum are conjugate across the scan line (x). From this follows a distance of 50.3 mm in
  front of surface 1, with a magnification of -2.12 across the scan line.
- With this distance the scan is linear: at 10, 20, 30 and 36 degrees the beam lands at 26.3, 52.3,
  78.5, 94.9 mm; 150 mm times the angle gives 26.2, 52.4, 78.5 and 94.2 mm. This also proves the
  asphere terms.
- Across the scan line (x) the focal length is 46.90 mm.
- The patent does not say about which axis the arcs of the toric surfaces turn.
- The table was read by an AI from the text of the patent and traced before it was taken.
