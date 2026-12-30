# Printer scanning optics whose f-theta lens is passed twice, with a cylinder mirror

- lens: US5757535A/scanning-optics
- source: US5757535A
- example: structure of the optical system of the second embodiment, text.md
- type: laser scanning lens, mirrors and lenses
- elements: 5
- surfaces: sphere, toroid, mirror, tilted
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 12.8
- wavelength_um: 0.78
- reading: AI

## Description

The scanning optics of a laser printer by Fuji Xerox. The beam goes through the f-theta lens to the
turning mirror and comes back through the same lens to the drum. Cylinder lenses act only along the
scan line, a cylinder lens in front and a cylinder mirror near the drum only across it. The beam is
wider than the face of the turning mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the laser wavelength, which the patent does not print. 780 nm is a guess.
- A coordinate break moves the axes for everything after it.
- Radii with two values: y: is in the plane of the scan line (y-z), x: in the plane across it (x-z).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: 2.4.
- Half field: 12.8 degrees.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -54.41 | 3 | 1.511183 | element 1, spherical lens |
| 2 | sphere | infinity | 117.5 | air |  |
| 3 | toroid | y: infinity, x: 55.26 | 5 | 1.511183 | element 2, cylinder lens |
| 4 | sphere | infinity | 147.9 | air |  |
| 5 | toroid | y: 122.67, x: infinity | 10 | 1.712268 | element 3, scanning lens L2, first pass |
| 6 | sphere | infinity | 26 | air |  |
| 7 | sphere | infinity | 9 | 1.60911 | element 4, scanning lens L1, first pass |
| 8 | toroid | y: 170.43, x: infinity | 18.5 | air |  |
| 9 | sphere | infinity | -18.5 | mirror | turning mirror (polygon), stop |
| 10 | toroid | y: 170.43, x: infinity | -9 | 1.60911 | scanning lens L1, second pass |
| 11 | sphere | infinity | -26 | air |  |
| 12 | sphere | infinity | -10 | 1.712268 | scanning lens L2, second pass |
| 13 | toroid | y: 122.67, x: infinity | -253.8 | air |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | toroid | y: infinity, x: 182.68 | 0 | mirror | cylinder mirror |
| 16 | coordinate break |  | 40.3 |  |  |
| 17 | sphere | infinity | 1.35 | 1.511183 | window |
| 18 | sphere | infinity | 80.65 | air | to the drum |
| 19 | sphere | infinity |  |  | image |

Materials are given by their refractive index. A mirror sends the light back into the material in
front of it.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 14 | 0 | 0 | 0 | 19 | 0 | decenter first |
| 16 | 0 | 0 | 0 | 19 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_along | image distance from the last lens | along the scan line | 376.1 | mm | 1 | printed | 253.8 + 122.3, structure of the optical system |
| image_across | image distance from the cylinder mirror | across the scan line, through the window | 122.3 | mm | 3 | printed | structure of the optical system |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Collimated light comes from one of the two collimator lenses with the focal length 12.5 mm.
- The text says in words that light goes through the scanning lens to the turning mirror and back.
  The printed distance of 211.4 from the cylinder lens to the turning mirror holds the scanning
  lens; 211.4 - 18.5 - 9 - 26 - 10 = 147.9 is left in front of it.
- The data have no signs of direction for the second radius of L2. With the signs used here
  everything meets: along the scan line the light comes together 376.41 mm behind the last lens face
  (drum at 376.1, moved to 375.64 by the window). Across it, the first line focus lies 0.14 mm from
  the turning mirror.
- The angle of 38 degrees at the cylinder mirror is taken as the angle between the light that comes
  and the light that goes, so the mirror is tilted by 19 degrees. Then the line focus on the drum
  lies 119.8 mm behind the mirror (printed: 122.3, by the window 121.8). With 38 degrees on each
  side it would lie at 93.8.
- The scanning lens is also inclined by 4 degrees across the scan line to keep reflected light away,
  and the window by 28 degrees. A plane mirror folds the way to the cylinder mirror. These three are
  left out here; the drawings show them.
- The turning mirror has a circle of 14 mm radius inside its faces. A face is 7.5 mm wide and cuts
  the beam: of the 5.4 mm printed behind the collimator lens, which grow to 16.9 mm at the mirror, a
  part 2.4 mm wide goes on. This is the entrance pupil.
- The table was read by an AI from the text of the patent and traced before it was taken.
