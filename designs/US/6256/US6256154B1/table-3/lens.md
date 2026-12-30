# Solid immersion mirror lens for optical discs, NA 1.5, with a small lens in front

- lens: US6256154B1/table-3
- source: US6256154B1
- example: TABLE 3 (FIG. 8)
- type: optical disc lens or collimator
- elements: 7
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.65
- reading: AI

## Description

A lens for an optical disc with light spots smaller than the diffraction limit in air. Light from a
glass fiber passes a prism and a small convex lens and enters a block of glass through a hollow
face. The flat rear face reflects it, a curved ring-shaped mirror on the front reflects it again,
and it meets inside the glass at the rear face, with a numerical aperture of 1.5. The disc lies so
close that the light crosses the gap as an evanescent wave. By Sony.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.44882 from surface 1.
- Stop: surface 1, the front face of the prism.
- Numerical aperture at the object 0.1.
- Fields, object height in mm, in y: 0, 0.075.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4 | 1.51452 | BK7, prism |
| 2 | sphere | infinity | 0.2 | air |  |
| 3 | sphere | 152.93265 | 0.2 | 1.77666 | SF11 |
| 4 | sphere | -4.30933 | 0.35 | air |  |
| 5 | sphere | -0.67 | 1.1842 | 1.8007 | S-LAH53 |
| 6 | sphere | infinity | -1.5158 | mirror | ring around the exit window |
| 7 | even asphere | 2.5308 | 1.5158 | mirror | ring around surface 5, silvered |
| 8 | sphere | infinity | 0.0003 | 1.5612 | BACD11 (adhesive) |
| 9 | sphere | infinity | 0.29367 | 1.8007 | S-LAH53 (substrate) |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.119192 | 1.63133E-04 | 2.75907E-05 | 1.47E-06 | 1.27E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_glass | focal length on the image side, in the glass |  | 0.7546 | mm | 0.004 | printed | TABLE 3 |
| magnification | magnification |  | 0.0666 |  | 0.000266 | printed | TABLE 3 |
| track | distance from object to image |  | 8.677 | mm | 0.001 | printed | TABLE 3 |
| na | numerical aperture at the image |  | 1.5 |  | 0.01 | printed | TABLE 3 |

## Printed but not compared

- Color error on the axis 44 nm for 5 nm of wavelength shift, curvature of the picture 49 nm at
  0.005 mm height.

## Notes

- The image lies in the glass, on the rear face of the substrate.
- The table prints the radius of the curved mirror as negative. The patent changes the sign after a
  reflection. Here the radius is positive because the mirror curves around a point behind it. The
  aspheric terms keep their printed sign: only then do all rays of the numerical aperture 1.5 meet
  in one point, to about 0.01 waves.
- The middle of the beam is lost: it falls on the parts of the two mirrors that let the light in and
  out. The patent does not print the diameters of these windows.
- The table was read by an AI from the text of the patent and traced before it was taken.
