# Off-axis Schmidt camera with a zinc sulfide plate, 332 mm, f/4

- lens: US5907442A/embodiment-2
- source: US5907442A
- example: Embodiment 2 in text.md
- type: telescope, mirrors and lenses
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 332.49
- f_number: 4
- half_field_deg: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera for looking at the ground or the sky from visible light to 13 um, by Canon. It is a Schmidt
camera with a thin aspheric plate of zinc sulfide in front of a spherical mirror. The picture lies
beside the light that comes in.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm). It is the known index of zinc sulfide, not printed
  in the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, field angle in deg, in y: 0, 1.4, 2.8.
- Image: surface 5, sphere with the radius -329.863.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop |
| 2 | sphere | infinity | 12.46 | 2.3677 | correction plate, zinc sulfide |
| 3 | even asphere | -60218.2 | 660 | air |  |
| 4 | sphere | -660 | -327.5079 | mirror | main mirror |
| 5 | sphere | -329.863 |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.43044E-10 | 1.82634E-16 | 2.27614E-20 | 1.48048E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 332.49 | mm | 1.33 | printed | Numeric values of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the middle of the picture lies 1.4 degrees beside the axis, and the picture reaches 1.4
  degrees to both sides of it.
- The patent prints 332.49 mm twice, as focal length and as distance from the main mirror to the
  picture. Both cannot be true. With the printed radius -60218.2 of surface 3 the focal length is
  332.49 mm at the d line, and the picture is 327.5 mm from the mirror. With +60218.2 it is the
  other way round. The printed radius is used here, with the calculated place of the picture.
- The patent names only the material, zinc sulfide.
- The stop stands on the axis here, because the patent prints no shift. The picture, 0 to 16 mm from
  the axis, then lies in the light that comes in. The real opening must stand beside the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
