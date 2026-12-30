# Tiny lens on a mask to measure the light of a stepper, 0.6 mm hole

- lens: US7088427B2/design-6
- source: US7088427B2
- example: Design 6, table 2
- type: lithography, lenses
- elements: 2
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 13.9
- wavelength_um: 0.2485
- reading: AI

## Description

A device to test the lamp side of a wafer stepper without opening the machine, by Litel. Hundreds of
tiny lenses sit on a mask. Each one makes a picture of the light source on the chrome side of the
mask, and the stepper itself copies that picture onto the wafer. The lens is a tiny ball segment of
quartz glass whose flat back carries a computer generated hologram, which flattens the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 248.5 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at 248.5 nm, in
  the first order. A negative C2 focuses. The patent gives the same terms as a1, a2 and a3 in µm.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 0.6.
- Half field: 13.9 degrees.
- Image: surface 4, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9755 | 2.1 | 1.50839 | small lens |
| 2 | infinity | 0.17 | air | hologram, diffractive |
| 3 | infinity | 3.81 | 1.50839 | reticle |
| 4 | infinity | 0 | air | chrome side of the reticle |

Materials are the index alone.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | 3E-03 | 2.8E-02 | 1E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance of the picture of a far source from the front side of the reticle | small rays along the axis | 3.81 | mm | 0.26 | printed | table 2: thickness RT of the reticle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the lens sizes as letters: RL is the radius, CL the thickness of the lens, AG the
  air gap, RT the thickness of the reticle and R_a the radius of the hole.
- The index of quartz glass is not printed. 1.50839 is the usual value near 248.4 nm.
- Traced: light from 0, 5, 10 and 13.9 degrees meets on the chrome side in spots of 17.1, 17.5, 18.8
  and 20.6 µm (rms diameter).
- The spots are nearly equal for all directions, but not at their smallest: along the axis the light
  comes together 0.25 mm in front of the chrome side. With the other sign of the hologram the spots
  at the edge are three times larger, so the sign taken here is right.
- The unit of a3 is printed as µm/mm^8; it must be µm/mm^6.
- Stop: the hole lies in a plate in front of the lens or on the reticle; its distance is not
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
