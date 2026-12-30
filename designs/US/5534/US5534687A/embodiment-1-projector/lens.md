# Autofocus lamp lens, 1 element and lamp body, 18.3 mm

- lens: US5534687A/embodiment-1-projector
- source: US5534687A
- example: Table 1, light projecting system in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.0913
- wavelength_um: 0.86
- reading: AI

## Description

The lens that throws the light of an infrared diode on the subject for camera autofocus. The diode
sits in a block of plastic with a round front; the lens has one aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent gives the index for the infrared light of the lamp, but not the wavelength in the
  table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the conic constant k as 1 for a sphere. K here is k - 1.

## System

- Object at a distance of 0.0001 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.17 | 1.54 | body of the lamp, element 1 |
| 2 | -1.35 | 12.33 | air |  |
| 3 | 95.538 | 4.5 | 1.48423 | element 2 |
| 4 | -9.5991 | 3938.247 | air | to the image, asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.2336 | 6.4823E-07 | 2.6688E-09 | 3.6944E-11 | 2.9195E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ffd_lens | distance from surface 3 to the focal point of the lens in front of it | surfaces 3 and 4 alone | 15.625 | mm | 0.4 | printed | Table 1 in text.md, 1.5 mm divided by the condition value 0.096 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Doubtful: the formula of the asphere is lost in the text. With K = k - 1 the lens is far from
  sharp at full aperture. With K = -k it would be sharper.
- The lens of the lamp has an outer diameter of 15 mm.
- The diode is on surface 1. The light comes to a focus 4.0 m in front of the camera; the patent
  speaks of subjects at 1 to 4 m.
- The lens in the camera is shifted by 1.2 mm and the diode by 1.5 mm, and the lens is tilted by 1
  degree. This is not in the table here.
- The table was read by an AI from the text of the patent and traced before it was taken.
