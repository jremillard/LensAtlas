# Tiny lens on a mask to measure the light of a stepper, 0.2 mm hole

- lens: US7088427B2/design-7
- source: US7088427B2
- example: Design 7, table 3
- type: lithography, lenses
- elements: 1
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
mask, and the stepper itself copies that picture onto the wafer. There is no lens at all, only a
computer generated hologram etched into the top of the mask itself.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 248.5 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at 248.5 nm, in
  the first order. A negative C2 focuses. The patent gives the same terms as a1, a2 and a3 in µm.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 0.2.
- Half field: 13.9 degrees.
- Image: surface 2, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.35 | 1.50839 | reticle, hologram on its top, diffractive |
| 2 | infinity | 0 | air | chrome side of the reticle |

Materials are the index alone.

| surface | C2 | C4 |
|---|---|---|
| 1 | -1.1793E-01 | 3.857E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance of the picture of a far source from the front side of the reticle | small rays along the axis | 6.35 | mm | 0.07 | printed | table 3: thickness RT of the reticle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- RT is the thickness of the reticle, R_a the radius of the hole. A misprint in the text: 248.5 µm
  stands for 248.5 nm.
- The index of quartz glass is not printed. 1.50839 is the usual value near 248.4 nm.
- Traced: light from 0, 5, 10 and 13.9 degrees meets on the chrome side in spots of 1.6, 1.2, 1.0
  and 2.8 µm (rms diameter).
- Stop: the hole lies in a plate in front of the lens or on the reticle; its distance is not
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
