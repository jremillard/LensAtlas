# Dyson lens for 157 nm, 1:1, NA 0.2

- lens: US6844972B2/table-1
- source: US6844972B2
- example: Table 1, FIG. 6, in text.md
- type: relay, Dyson type
- elements: 1
- surfaces: sphere, mirror
- materials: refractive index
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.2
- wavelength_um: 0.15763
- reading: AI

## Description

A Dyson system for making chips: one thick lens and one concave mirror with a common center. Object
and image lie side by side on the flat face of the lens. The patent turns the crystal and the
polarization to cancel the double refraction of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 100 from surface 1, in a medium 1.5587.
- Stop: surface 2.
- Numerical aperture at the object 0.2.
- Field: object heights up to 7.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -100 | 178.987 | air | front of the lens; object in its center of curvature |
| 2 | sphere | -278.987 | -178.987 | mirror | concave mirror, stop |
| 3 | sphere | -100 | -100 | 1.5587 | the lens, second pass, to the image |
| 4 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | heights 7 and -7 mm, in text.md |
| image | paraxial image behind the last surface |  | -100 | mm | 0.1 | printed | Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object and image lie on the flat face of the lens, which is surface 1 of the patent. The light
  passes the lens on the way out and back; the way out is the object distance here.
- The index is the one for which the printed radii obey the Dyson rule: R1 = R2 (n-1)/n gives
  1.5587.
- The table was read by an AI from the text of the patent and traced before it was taken.
