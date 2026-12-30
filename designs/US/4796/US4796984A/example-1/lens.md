# Copier lens 1:1 of concentric mirrors with a meniscus lens between them, numerical aperture 0.28, ring field

- lens: US4796984A/example-1
- source: US4796984A
- example: EXAMPLE 1, TABLE 1
- type: relay
- elements: 1
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.28
- wavelength_um: 0.55
- reading: AI

## Description

A system for a copying machine or for copying fine patterns that pictures an object in its natural
size. Two large mirrors and a small one stand one inside the other with nearly the same center, as
in the ring-field mirror system of Offner. A glass lens with two curved faces between the mirrors,
passed four times, corrects the picture over a wider ring. The small mirror is a silvered part of
this lens. The picture is sharp in a ring 56 to 59 mm beside the axis, wide enough for a slit of 3
mm. By the National Research Development Corporation, from the patent "Optical imaging systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent does not say for which wavelength the refractive index holds. It is used for all light
  here.
- The patent prints centimeters. All lengths are converted to mm here. The object plane is a plane
  at right angles to the axis.

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 5, the small mirror.
- Aperture: numerical aperture at the object 0.28.
- Fields, object height in mm: 56, 57.5, 59. They lie in a ring around the axis.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -100 | 26.22 | 1.501 | used diameter 156 mm |
| 2 | sphere | -126.22 | 104.876 | air | used diameter 182 mm |
| 3 | sphere | -231.096 | -104.876 | mirror | mirror M1, used diameter 256 mm |
| 4 | sphere | -126.22 | -26.22 | 1.501 |  |
| 5 | sphere | -100 | 26.22 | mirror | mirror M2, used diameter 56 mm |
| 6 | sphere | -126.22 | 104.876 | air |  |
| 7 | sphere | -231.096 | -104.876 | mirror | mirror M3, used diameter 256 mm |
| 8 | sphere | -126.22 | -26.22 | 1.501 | used diameter 182 mm |
| 9 | sphere | -100 | -100 | air | used diameter 156 mm |
| 10 | sphere | infinity |  |  | image |

Materials are the index alone. The patent prints no Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | -1 |  | 0.002 | printed | text: 1:1 copier lens |
| bf | distance of the image from the last surface | paraxial | -100 | mm | 0.1 | printed | TABLE 1 |

## Printed but not compared

- Nothing else is printed as a number.

## Notes

- Check: a full cone of light from the object heights 56, 57.5 and 59 mm was traced. The rays meet
  within 0.1 to 0.5 um (rms diameter).
- The table was read by an AI from the text of the patent and traced before it was taken.
