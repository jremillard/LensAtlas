# Copier lens 1:1 of concentric mirrors with a glass block between them, numerical aperture 0.23, ring field

- lens: US4796984A/example-2
- source: US4796984A
- example: EXAMPLE 2, TABLE 2
- type: relay
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.23
- wavelength_um: 0.55
- reading: AI

## Description

A system for a copying machine or for copying fine patterns that pictures an object in its natural
size. Two large mirrors and a small one stand one inside the other with nearly the same center, as
in the ring-field mirror system of Offner. The space between the mirrors is filled with glass, and
the large mirror is the silvered back of it. The small mirror stands just inside the front face. The
picture is sharp in a ring 55 to 60 mm beside the axis, wide enough for a slit of 5 mm. By the
National Research Development Corporation, from the patent "Optical imaging systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent does not say for which wavelength the refractive index holds. It is used for all light
  here.
- The patent prints centimeters. All lengths are converted to mm here. The object plane is a plane
  at right angles to the axis.

## System

- Object at a distance of 130 from surface 1.
- Stop: surface 4, the small mirror.
- Aperture: numerical aperture at the object 0.23.
- Fields, object height in mm: 55, 57.5, 60. They lie in a ring around the axis.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -130 | 249.032 | 1.5 | used diameter 167 mm |
| 2 | sphere | -379.032 | -249.032 | mirror | large mirror, used diameter 362 mm |
| 3 | sphere | -130 | -14.344 | air |  |
| 4 | sphere | -115.656 | 14.344 | mirror | mirror M2, used diameter 52 mm |
| 5 | sphere | -130 | 249.032 | 1.5 |  |
| 6 | sphere | -379.032 | -249.032 | mirror | mirror M3, used diameter 362 mm |
| 7 | sphere | -130 | -130 | air | used diameter 167 mm |
| 8 | sphere | infinity |  |  | image |

Materials are the index alone. The patent prints no Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | -1 |  | 0.002 | printed | text: 1:1 copier lens |
| bf | distance of the image from the last surface | paraxial | -130 | mm | 0.1 | printed | TABLE 2 |

## Printed but not compared

- Nothing else is printed as a number.

## Notes

- Check: a full cone of light from the object heights 55, 57.5 and 60 mm was traced. The rays meet
  within 0.2 to 0.9 um (rms diameter).
- The table prints the index of the glass behind surface 5 as -1.5000. The light runs forward there,
  so it is taken as 1.5, as for the same glass behind surface 1.
- The table calls surface 2 "M2", like the small mirror. It is the large mirror, passed for the
  first time.
- The table was read by an AI from the text of the patent and traced before it was taken.
