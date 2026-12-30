# Tiny lens on a mask to measure the light of a stepper, 0.2 mm hole

- lens: US7088427B2/design-1
- source: US7088427B2
- example: Design 1, table 1
- type: lithography, lenses
- elements: 2
- surfaces: sphere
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
quartz glass with a flat back.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 248.5 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 0.2.
- Half field: 13.9 degrees.
- Image: surface 4, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0635 | 2.1 | 1.50839 | small lens |
| 2 | infinity | 0.17 | air |  |
| 3 | infinity | 3.81 | 1.50839 | reticle |
| 4 | infinity | 0 | air | chrome side of the reticle |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance of the picture of a far source from the front side of the reticle | small rays along the axis | 3.81 | mm | 0.05 | printed | table 1: thickness RT of the reticle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the lens sizes as letters: RL is the radius, CL the thickness of the lens, AG the
  air gap, RT the thickness of the reticle and R_a the radius of the hole.
- The index of quartz glass is not printed. 1.50839 is the usual value near 248.4 nm.
- Traced: light from 0, 5, 10 and 13.9 degrees meets on the chrome side in spots of 1.1, 1.9, 4.6
  and 8.1 µm (rms diameter). The text says that the spots of design 1 are smaller than 15 µm.
- Stop: the hole lies in a plate in front of the lens or on the reticle; its distance is not
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
