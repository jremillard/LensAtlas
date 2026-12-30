# Seeker mirror lens for a camera and a laser detector at once, 419 mm F/3.9, camera path

- lens: US4106855A/visible-mode
- source: US4106855A
- example: TABLE 2, visible mode
- type: telescope objective
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 419.1
- f_number: 3.9
- wavelength_um: 0.55
- reading: AI

## Description

A mirror lens (catadioptric objective) that looks through a glass dome, for a seeker that is turned
to and fro behind the dome. Visible light goes to a television camera and the light of a laser to a
detector, both at once. This is the path of the visible light: through the dome, two lenses and onto
a mirror with its silver on the back, then onto a small second mirror, and back through the hole of
the first one. By Martin Marietta, from the patent "Lens element incorporating narrow bandpass
filter and usable in dual mode".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent does not say for which wavelength the refractive indices hold. They are used for all
  light here.
- The patent prints inches. All lengths are converted to mm here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: F/3.9, entrance pupil diameter 106.68 mm.
- Field: not given in the lens table.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 107.95 | 6.35 | 1.507 | dome L1, first face |
| 2 | sphere | 101.6 | 21.59 | air | dome L1, second face |
| 3 | sphere | 211.9884 | 17.78 | 1.602 | L2 |
| 4 | sphere | 355.4222 | 26.67 | air | L2 |
| 5 | sphere | -98.298 | 7.493 | 1.602 | corrector lens L3 |
| 6 | sphere | -98.298 | 16.8148 | air | corrector lens L3 |
| 7 | sphere | -125.5268 | 9.5758 | 1.569 | Mangin mirror M1, front |
| 8 | sphere | -170.18 | -9.5758 | mirror | Mangin mirror M1, silvered back |
| 9 | sphere | -125.5268 | -16.8148 | air | Mangin mirror M1, front, second pass |
| 10 | sphere | -98.298 | -7.493 | 1.602 | corrector lens L3, second pass |
| 11 | sphere | -98.298 | -16.8148 | air | corrector lens L3, second pass |
| 12 | sphere | -101.6 | 16.8148 | mirror | second mirror M2, reflects visible light |
| 13 | sphere | -98.298 | 7.493 | 1.602 | corrector lens L3, third pass |
| 14 | sphere | -98.298 | 26.3906 | air | corrector lens L3, third pass, on through the hole of M1 |
| 15 | sphere | infinity | 142.24 | air | plane of the back of M1, in the middle of its hole |
| 16 | sphere | infinity |  |  | image |

Materials are the index alone. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | visible mode | 419.1 | mm | 1.68 | printed | TABLE 2 |
| bf | back focus, from the plane of the back of mirror M1 | paraxial | 142.24 | mm | 2 | printed | TABLE 2: measured from rear vertex of Mangin mirror |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length (16.5 inches) and back focus (5.6 inches) are 1 % and 4 % larger than
  those of the table (16.35 and 5.39 inches). The radii and thicknesses fit the general rules of
  TABLE 1 of the patent, and the laser path of the same table gives its printed 3.0 inches, so the
  table is kept as printed. The index 1.507 is that of ordinary BK7 glass at 1.06 um, not in visible
  light, so the table is probably made for the laser. Higher indices for visible light close only a
  small part of the gap.
- The table was read by an AI from the text of the patent and traced before it was taken.
