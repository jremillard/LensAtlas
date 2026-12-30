# Wide-angle end part of a holographic pattern projector, 442 nm

- lens: US5642209A/tail-442nm
- source: US5642209A
- example: Lens data for elements 16 to 21, in text.md
- type: objective
- elements: 6
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 40.7275
- half_field_deg: 24
- wavelength_um: 0.441567
- reading: AI

## Description

A system that projects several laser beams into a light-sensitive plastic. Their interference writes
a honeycomb pattern, for eyeglass lenses that let light through only from the front. This is the end
part. It spreads the beams over a cone of 140 degrees with even angles.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive indices are those at 441.567 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 in front of surface 1.
- Entrance pupil diameter 3.38.
- Half field: 24 degrees.
- Image: surface 13, sphere with the radius -27.0688.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9858 | 2.1 | 1.71594 | element 16, SF8 |
| 2 | -10.9808 | 0.8313 | air |  |
| 3 | -7.2475 | 2.2 | 1.71594 | element 17, SF8 |
| 4 | -4.5262 | 0.508 | air |  |
| 5 | -8.1303 | 1.8 | 1.71594 | element 18, SF8 |
| 6 | -25.7159 | 2.3619 | air |  |
| 7 | -3.38 | 1.8 | 1.71594 | element 19, SF8 |
| 8 | -69.3526 | 4.3461 | air |  |
| 9 | -5.4986 | 1.8 | 1.439141 | element 20, calcium fluoride |
| 10 | -13.66506 | 5.6694 | air | asphere |
| 11 | -9.6672 | 2.5 | 1.507149 | element 21, BSL3 |
| 12 | -14.5 | 12.5 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.901756 | 1.00587E-05 | 1.26275E-07 | -9.18333E-10 | 2.41528E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.7275 | mm | 0.163 | printed | Lens data for elements 16 to 21, in text.md |
| bf | paraxial image behind the last surface |  | -27.4299 | mm | 0.02 | printed | Lens data for elements 16 to 21, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is negative: -40.7275 mm. The light spreads behind the lens and seems to come
  from a point 27.43 mm in front of its last surface.
- The image surface is the curved surface that is exposed. The light is not focused there; the beams
  cross and interfere.
- The printed curvature of the asphere, -0.07317931, was turned into a radius.
- The table was read by an AI from the text of the patent and traced before it was taken.
