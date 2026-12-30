# Beam shaping optics of a particle counter with a strip laser diode

- lens: US6859277B2/table-1
- source: US6859277B2
- example: Table I
- type: laser beam shaping optics
- elements: 4
- surfaces: sphere, toroid, even asphere, ideal lens
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: -1.487864
- half_field_deg: 0
- numerical_aperture: 0.0697565
- wavelength_um: 0.68
- reading: AI

## Description

Optics of a counter for dust particles in clean rooms, by Particle Measuring Systems. The light of a
wide strip laser diode is made into a flat, narrow beam that crosses the jet of air. An aspheric
lens collects the light, and two cylinder lenses work on the two directions: along y (the thin
direction, about 35 um in the patent) the beam comes to a focus, along x it stays almost parallel.
The first surface is no real lens: it stands for the astigmatism of the laser diode.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: a cylinder, curved only along x or along y.
- Ideal lens (surface 1): it changes only the slope in y, by -16 times the height y. This is the
  surface "PARAX_XY" of the program Zemax with the powers 0 in x and 16 in y.
- The refractive indices are those at 680 nm, as printed.

## System

- Object at a distance of 0.541 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.0697565.
- Half field: 0 degrees.
- Wavelengths: 0.68 um. The main one is 0.68 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | ideal lens | infinity | 0.1319285 | air | stop; ideal cylinder lens, focal length 0.0625 in y, no power in x |
| 2 | sphere | infinity | 0.001394947 | air |  |
| 3 | sphere | infinity | 0.25 | 1.51361483 | BK7, window of the laser |
| 4 | sphere | infinity | 2.55317 | air |  |
| 5 | even asphere | 19.9223 | 2.94 | 1.60044174 | C0550, collimating lens |
| 6 | even asphere | -2.944996 | 2.5 | air |  |
| 7 | toroid | y: infinity, x: -13.75 | 2.5 | 1.51361483 | BK7 |
| 8 | sphere | infinity | 2.5 | air |  |
| 9 | toroid | y: 50, x: infinity | 2.5 | 1.51361483 | BK7 |
| 10 | sphere | infinity | 111.2 | air |  |
| 11 | sphere | infinity |  |  | image |

Materials are refractive indices.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -0.0042371 | 6.3484E-4 | -3.46526E-5 | 0 |
| 6 | -0.481104 | 2.89094E-5 | 3.76282E-5 | -3.26442E-6 | 1.17572E-6 |


## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the plane y |  | -1.487864 | mm | 0.006 | printed | Table I, text.md: Effective Focal Length |
| bf | distance from surface 10 to the focus in the plane y | object at infinity | 105.4692 | mm | 0.1 | printed | Table I, text.md: Back Focal Length |
| fno | working F-number in the plane y: 1 / (2 sin of the angle of the edge ray at the image) | edge of the light cone | 26.5604 |  | 0.27 | printed | Table I, text.md: F/# calculations, Tan |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table I is a complete listing of the program Zemax. Focal length and back focus follow from it to
  all printed digits (-1.48786 and 105.4687 mm).
- The text calls the second lens an achromatic lens; in the listing it is a single cylinder lens.
- Ray trace: in the plane y the edge ray meets the image 0.007 mm from the axis. In x the beam is
  1.4 mm wide there and almost parallel (it seems to come from a line 220 mm in front).
- The table was read by an AI from the text of the patent and traced before it was taken.
