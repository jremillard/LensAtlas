# Imaging spectrometer with two mirrors and a prism pair, same size, F/3.76

- lens: US4743112A/table-1
- source: US4743112A
- example: Table 1 (first embodiment), in text.md
- type: spectrometer
- elements: 4
- surfaces: sphere, conic, mirror, tilted
- materials: glass names
- configurations: 1
- object: finite
- magnification: -1.000146
- wavelength_um: 0.43584 to 0.70652
- reading: AI

## Description

A camera for airplanes and satellites that takes one line of the ground and spreads each of its
points into a spectrum, by the Santa Barbara Research Center (Hughes), from the patent "Imaging
spectrometer". The line lies on a slit. A large concave mirror and a small convex mirror with the
same center copy the slit at the same size, as in the mask machines of Offner. The light goes twice
through a pair of prisms of two glasses, which spreads the colors. Everything is small and the
picture is flat.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative while the light runs to the
  left. The material after a mirror is the one before it.
- Materials are given by name. The index is that at the d line (587.6 nm), see below the table.
- Conic: z = c r² / (1 + sqrt(1 - (1+K) c² r²)), where c = 1/radius and r is the distance from the
  axis. K is the usual conic constant (0 is a sphere).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 94 from surface 1. It is a slit along x at y = 25.
- Stop: surface 7.
- Aperture: 26.35794 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 25), (10, 25).
- Wavelengths: 0.43584, 0.48613, 0.58756, 0.65627, 0.70652 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 3593.109902 | 5 | TiF6 | patent surface 101, first prism |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 5 | PSK53 | patent surface 102, second prism |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 100 | air | patent surface 103 |
| 6 | sphere | -200.355447 | -99.632397 | mirror | patent surface 104, concave mirror |
| 7 | conic | -100 | 99.632397 | mirror | patent surface 105, convex mirror, stop |
| 8 | sphere | -200.355447 | -100 | mirror | patent surface 106, concave mirror again |
| 9 | sphere | infinity | -5 | PSK53 | patent surface 107, second prism again |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -5 | TiF6 | patent surface 108, first prism again |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 3593.109902 | -92.725147 | air | patent surface 109 |
| 14 | sphere | infinity |  |  | patent surface 110, detector, image |

Index at 587.6 nm: TiF6 1.6165, PSK53 1.62014.

| surface | K |
|---|---|
| 7 | 0.0254511 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 10 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -10 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 10 | 0 | 0 | decenter first |
| 12 | 0 | 0 | -10 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial at 587.6 nm, all tilts set to zero | -1.000146 |  | 0.00002 | printed | last lines of Table 1 |
| f | focal length | paraxial at 587.6 nm, all tilts set to zero, sign as printed | 4217.4383 | mm | 1 | printed | last lines of Table 1 |

## Printed but not compared

- Back focus -92.7251 mm: it is the place that was chosen for the detector. The paraxial image is
  0.04 mm further away.
- F-number -3.76 and the other numbers in the last lines of Table 1.

## Notes

- Index: the patent names the glasses of Schott and prints no index. 1.6165 for TiF6 is its catalog
  value (code 616310), 1.62014 for PSK53 comes from the data of Schott's N-PSK53. With both the
  focal length is 4217.454 mm, printed 4217.438, and the magnification agrees in all digits.
- Magnification: the patent prints it without a sign. The picture is upside down.
- Check: light from the slit at y = 25 was traced with all tilts. At 587.6 nm it meets within 0.004
  mm. The other glass of the pair moves blue light (486.1 nm) by about 0.25 mm and red light (656.3
  nm) by 0.1 mm to the other side. That is the spectrum.
- Tilt: the patent gives ALPHA in the way of the program ACCOS V. With the other sign the spectrum
  runs the other way, and the sharpness hardly changes.
- Aperture: the patent prints the height of the edge ray at the stop, 13.17897 mm.
- Fields: 25 mm is the printed reference object height. The length of the slit is not printed, 10 mm
  was chosen here.
- The second embodiment (Table 2) is left out. Its tilts do not add up to zero, and the light does
  not come to the place of the detector with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
