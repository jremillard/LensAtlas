# Laser scanner with a polygon and two curved mirrors, without bow

- lens: US4682842A/table-2
- source: US4682842A
- example: Table II, in text.md
- type: laser scanning system
- elements: 4 mirrors (the polygon counts twice)
- surfaces: conic, mirror, tilted and decentered
- materials: mirrors
- configurations: 6
- object: finite
- wavelength_um: 0.8
- reading: AI

## Description

The scanner of a laser printer without any lens, by Xerox. The beam meets the same facet of a
slanted polygon twice. Between the two reflections it goes over two fixed hyperbolic mirrors that
focus it and cancel the wobble of the facets. In this design the scan line is also straight.

## Conventions

- Lengths in mm, converted from inches (1 inch = 25.4 mm). A radius is positive if its center of
  curvature is to the right (towards positive z).
- Thickness is the distance to the next surface along the z axis of the surface. The axes do not
  turn around at a mirror, so after a mirror the light can run against z.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- Conic: z = c r² / (1 + sqrt(1 - (1+K) c² r²)), with c = 1/radius. K is the usual conic constant (0
  is a sphere).
- The scan line runs along x. The scan comes from the turning of the polygon, columns b4 to b25.

## System

- Object: a point 159.194 in front of surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.169.
- Field: not given in the text.
- Wavelengths: 0.8 um. The main one is 0.8 um.
- Image: surface 30, plane.

| position | b4 | b9 | b20 | b25 | a6 | a7 | a22 | a23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 2.2192 | -2.2192 | -2.2192 | 2.2192 | 0 | 0 | 0 | 0 |
| 3 | 4.4384 | -4.4384 | -4.4384 | 4.4384 | 0 | 0 | 0 | 0 |
| 4 | 6.6576 | -6.6576 | -6.6576 | 6.6576 | 0 | 0 | 0 | 0 |
| 5 | 8.8768 | -8.8768 | -8.8768 | 8.8768 | 0 | 0 | 0 | 0 |
| 6 | 8.8768 | -8.8768 | -8.8768 | 8.8768 | 0.05 | -0.05 | 0.05 | -0.05 |

The columns b4 to b25 are the turning of the polygon and a6 to a23 the wobble of the facet, in
degrees. The numbers in the names are those of the patent. Position 1 is the middle of the scan,
position 5 its end, position 6 the same with a facet that is tilted by 3 arc minutes.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 38.1 | air | start plane, stop; surface 1 in the patent |
| 2 | coordinate break |  | 0 |  | surface 2 in the patent |
| 3 | coordinate break |  | 38.1 |  | surface 3 in the patent, to the axis of the polygon |
| 4 | coordinate break |  | -38.1 |  | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  | surface 5 in the patent |
| 6 | coordinate break |  | 0 |  | surface 6 in the patent |
| 7 | sphere | infinity | 0 | mirror | facet of the polygon, first reflection |
| 8 | coordinate break |  | 0 |  | surface 7 in the patent |
| 9 | coordinate break |  | 38.1 |  | surface 8 in the patent, to the axis of the polygon |
| 10 | coordinate break |  | -38.1 |  | surface 9 in the patent |
| 11 | coordinate break |  | 0 |  | surface 10 in the patent |
| 12 | coordinate break |  | 0 |  | surface 11 in the patent |
| 13 | coordinate break |  | -14.81361 |  | surface 12 in the patent |
| 14 | conic | 273.5365 | -16.613 | mirror | fixed mirror 18 |
| 15 | coordinate break |  | 19.11838 |  | surface 14 in the patent |
| 16 | conic | -223.7284 | -14.6445 | mirror | fixed mirror 20 |
| 17 | coordinate break |  | 0 |  | back to the axes of surface 2 in the patent (RETU 2) |
| 18 | coordinate break |  | 0 |  | surface 17 in the patent |
| 19 | coordinate break |  | 0 |  | surface 18 in the patent |
| 20 | coordinate break |  | -38.1 |  | surface 19 in the patent, to the axis of the polygon |
| 21 | coordinate break |  | 38.1 |  | surface 20 in the patent |
| 22 | coordinate break |  | 0 |  | surface 21 in the patent |
| 23 | coordinate break |  | 0 |  | surface 22 in the patent |
| 24 | sphere | infinity | 0 | mirror | facet of the polygon, second reflection |
| 25 | coordinate break |  | 0 |  | surface 23 in the patent |
| 26 | coordinate break |  | -38.1 |  | surface 24 in the patent, to the axis of the polygon |
| 27 | coordinate break |  | 38.1 |  | surface 25 in the patent |
| 28 | coordinate break |  | 0 |  | surface 26 in the patent |
| 29 | coordinate break |  | 190.5 |  | surface 27 in the patent |
| 30 | sphere | infinity |  |  | image, the drum of the printer |

| surface | K |
|---|---|
| 14 | -305.03317261 |
| 16 | -114.53850555 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 15 | 0 | 0 | decenter first |
| 3 | 0 | 0 | 8.3 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 0 | b4 | 0 | decenter first |
| 5 | 0 | 0 | -8.3 | 0 | 0 | decenter first |
| 6 | 0 | 0 | a6 | 0 | 0 | decenter first |
| 8 | 0 | 0 | a7 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 8.3 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 0 | b9 | 0 | decenter first |
| 11 | 0 | 0 | -8.3 | 0 | 0 | decenter first |
| 12 | 0 | 0 | 15 | 0 | 0 | decenter first |
| 13 | 0 | 0 | 38.902 | 0 | 0 | decenter first |
| 15 | 0 | 0 | 81.8156 | 0 | 0 | decenter first |
| 17 | 0 | 31.10653 | -135.7176 | 0 | 0 | decenter first |
| 18 | 0 | 0 | 90 | 0 | 0 | decenter first |
| 19 | 0 | 0 | 90 | 0 | 0 | decenter first |
| 20 | 0 | 0 | 8.3 | 0 | 0 | decenter first |
| 21 | 0 | 0 | 0 | b20 | 0 | decenter first |
| 22 | 0 | 0 | -8.3 | 0 | 0 | decenter first |
| 23 | 0 | 0 | a22 | 0 | 0 | decenter first |
| 25 | 0 | 0 | a23 | 0 | 0 | decenter first |
| 26 | 0 | 0 | 8.3 | 0 | 0 | decenter first |
| 27 | 0 | 0 | 0 | b25 | 0 | decenter first |
| 28 | 0 | 0 | -8.3 | 0 | 0 | decenter first |
| 29 | 0 | 0 | 4.759 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place of the ray in the middle of the beam in the image plane, distance from the middle | position 1 | 0 | mm | 0.02 | printed | Table II, text.md: position 1 is the center of the scan |
| bow | bow: height y of the ray in the middle of the beam in the image plane, position 1 minus position 5 | positions 1 and 5 | 0 | mm | 0.02 | printed | text.md: the system is bow-free |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints curvatures (0.09285782, -0.11353053 per inch) and the listing of the program
  Code V. Rows of the listing that do nothing are left out. The step back to earlier axes ("RETU 2")
  was turned into one shift and tilt with the numbers of the table.
- Check: the beam comes back to the same point of the facet in the middle of the scan, meets it at
  the printed angle and is sharp in the image plane (3 um in y and 1 um in x for the whole beam in
  the middle of the scan, geometric).
- Scan positions 1 to 5 from the ray trace: 0.00, 28.84, 58.81, 91.21, 127.80 mm from the middle.
  The end agrees with the formula of the patent, 8.200389 inches × tan(31.53°) = 5.031 inches =
  127.80 mm.
- Tilting the facet by 3 arc minutes at the end of the scan moves the spot by 0.021 mm across the
  scan line and 0.013 mm along it. Without the correction it would be some 0.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
