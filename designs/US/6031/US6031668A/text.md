# Optical imaging system

Text of US6031668A as published by the US patent office. It is included for reference and is not covered by
the MIT license of this repository. The office's text can have reading errors in its numbers. The PDF
is the original: see [source.md](source.md).

## Abstract

An optical imaging system includes a rod lens array, whose individual lenses have a refractive index distribution optimized for high resolving power, which can be expressed by
n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +h.sub.4 .multidot.(g.multidot.r).sup.4 +h.sub.6 .multidot.(g.multidot.r).sup.6 }(Eq. 93)
wherein r is a radial distance from an optical axis of said rod lenses, n.sub.0 is the refractive index at the optical axis of said rod lenses, and g, h.sub.4 and h.sub.6 are coefficients of the refractive index distribution. The refractive index distribution coefficients h.sub.4 and h.sub.6 are defined, using parameters a, b, c, and d, as
c-d.ltoreq.h.sub.4 .ltoreq.c+d                             (Eq. 94)
{(h.sub.4 -c)/d}.sup.2 +[{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 95)

## Background and drawings

(1) FIELD OF THE INVENTION
(2) This invention relates to an optical imaging system used in an image transmission portion of, for example, a facsimile device or a copier. More particularly, the invention relates to an optical imaging system comprising a plurality of rod lenses arranged in an array.
(3) BACKGROUND OF THE INVENTION
(4) Optical imaging systems comprising a plurality of rod lenses with a refractive index distribution in a radial direction that are arranged in an array are widely used in the image transmission portion of, for example, facsimile devices or copiers.
(5) The refractive index distribution of such rod lenses can be expressed, for example by
(6) n(r).sup.2 n=.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +h.sub.4 .multidot.(g.multidot.r).sup.4 +h.sub.6 .multidot.(g.multidot.r).sup.6 }(Eq. 25)
(7) wherein r is the radial distance from the optical axis of the rod lens, n(r) is the refractive index at the radial distance r from the optical axis of the rod lenses, n.sub.0 is the refractive index at the optical axis of the rod lens (center a refractive index), and g, h.sub.4 and h.sub.6 are coefficients for the refractive index distribution.
(8) Conventionally, the resolving power demanded from such a rod lens array called for an MTF (modulation transfer function) of at least 60% when a pattern of 4-6 line-pairs/mm (ca. 200 dpi-300 dpi) was imaged. To meet this demand, it was sufficient to control only g or both g and h.sub.4 of the refractive index distribution coefficients for the rod lens.
(9) Recently, however, with the steadily rising quality of printers and scanners, there is a demand for rod lens arrays with a resolving power of at least 12 line-pairs/mm (ca. 600 dpi). To realize a rod lens array having such a high resolving power, all refractive index distribution coefficients including h.sub.6 have to be controlled precisely during design and fabrication of the rod lens array.
(10) It is possible to determine the optimum refractive index distribution coefficients for correcting the spherical aberration on the optical axis of a single rod lens. However, in the case of a plurality of rod lenses arranged in an array, not only spherical aberration, image curvature and astigmatism of the individual lenses, but also the overlapping of images from neighboring lenses may change the resolving power.
(11) The optimum refractive index distribution changes also with the brightness of the rod lenses. For example, in the case of bright rod lenses with a large aperture angle, the refractive index distribution coefficients for a small axial spherical aberration are very different from the refractive index distribution coefficients for a small image curvature. The best resolving power can be attained by striking a balance between the two.
(12) The overlapping degree is given by
(13) m=X.sub.0 /2r.sub.0                                        (Eq. 26)
(14) wherein r.sub.0 is the effective radius of the lens portion, that is the radius of the portion of the rod lenses that functions as a lens, and X.sub.0 is the image radius that a single rod lens projects onto the image plane (field of view). Here, X.sub.0 is defined as X.sub.0 =-r.sub.0 /cos(Z.sub.0 .pi./P), wherein Z.sub.0 is the rod lens length and P is the one-pitch length of the rod lens. Even if the rod lenses have the same refractive index distribution, the overlapping degree is dependent upon the length of the lenses, and thus changes the resolving power.
(15) Consequently, to attain a high resolving power, the refractive index distribution coefficients have to be determined separately in accordance with at least the numerical angle and the overlapping degree of each rod lens.
(16) The present invention has been developed with consideration of these facts. The purpose of the present invention is to provide an optical imaging system comprising a plurality of rod lenses arranged in an array, and having a refractive index distribution that is ideal for attaining a high resolving power.
(17) SUMMARY OF THE INVENTION
(18) In order to achieve these purposes, a first configuration of an optical imaging system for focusing light from a manuscript (i.e. object) plane onto an image plane in accordance with the present invention comprises a rod lens array having a plurality of rod lenses with a refractive index distribution in a radial direction that are arranged in one row so that their optical axes are parallel. The refractive index distribution of the rod lenses can be expressed by
(19) n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +h.sub.4 .multidot.(g.multidot.r).sup.4 +h.sub.6 .multidot.(g.multidot.r).sup.6 }(Eq. 27)
(20) wherein r is a radial distance from an optical axis of the rod lenses, n.sub.0 is the refractive index on the optical axis of the rod lenses, and g, h.sub.4 and h.sub.6 are coefficients of the refractive index distribution. Constants a, b, c, d, and e are given by
(21) a=-10.sup.LA
(22) LA=3.632-24.54(g.multidot.r.sub.0)+102.4(g.multidot.r.sub.0).sup.2 -172.8(g.multidot.r.sub.0).sup.3                          (Eq. 28)
(23) b=10.sup.LB
(24) LB=3.729-28.78(g.multidot.r.sub.0)+131.4(g.multidot.r.sub.0).sup.2 -238.6(g.multidot.r.sub.0).sup.3                          (Eq. 29)
(25) c=1                                                        (Eq. 30)
(26) d=10.sup.LD .multidot.(1.789-0.6063 m+0.06225 m.sup.2)
(27) LD=2.216-18.01(g.multidot.r.sub.0)+53.51(g.multidot.r.sub.0).sup.2 -73.59(g.multidot.r.sub.0).sup.3                          (Eq. 31)
(28) e=10.sup.LE .multidot.10.sup.LE2
(29) LE=5.327-47.81(g.multidot.r.sub.0)+197.7(g.multidot.r.sub.0).sup.2 -334.2(g.multidot.r.sub.0).sup.3
(30) LE2=0.2460-0.1669 m+0.00056 m.sup.2                        (Eq. 32)
(31) wherein r.sub.0 is a radius of a portion of the rod lenses functioning as a lens, and m is an overlapping degree. The refractive index distribution coefficients h.sub.4 and h.sub.6 are in ranges defined by
(32) c-d.ltoreq.h.sub.4 .ltoreq.c+d                             (Eq. 33)
(33) {(h.sub.4 -c)/d}.sup.2 +[{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 34)
(34) According to this first configuration, an optical imaging system can be realized, which comprises a plurality of rod lenses, arranged in an array, that have a suitable refractive index distribution for attaining a high resolving power of at least 12 line-pairs/mm (ca. 600 dpi) if the outer diameter of the lenses is 0.6 mm.
(35) In the first configuration of the optical imaging system, it is preferable that the refractive distribution coefficients h.sub.4 and h.sub.6 are in ranges defined by
(36) c-d/2.ltoreq.h.sub.4 .ltoreq.c+d/2                         (Eq. 35)
(37) {2(h.sub.4 -c)/d}.sup.2 +[2{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 36)
(38) According to this configuration, an optical imaging system with a more preferable refractive index distribution can be realized.
(39) In the first configuration of the optical imaging system, it is preferable that the refractive index n.sub.0 at the optical axis of the rod lenses is in a range of 1.4.ltoreq.n.sub.0 .ltoreq.1.8.
(40) In the first configuration of the optical imaging system, it is preferable that the product g.multidot.r.sub.0 of the refractive index distribution coefficient g and the radius r.sub.0 of the portion of the rod lenses functioning as a lens is in a range of 0.04.ltoreq.g.multidot.r.sub.0 .ltoreq.0.27. If g.multidot.r.sub.0 is smaller than 0.04, the image becomes too dark and the time for scanning etc. becomes long. If g.multidot.r.sub.0 is larger than 0.27, the influence of the image curvature and the astigmatism becomes too large and the resolving power decreases.
(41) In the first configuration of the optical imaging system, it is preferable that the refractive index distribution of the rod lenses is given by
(42) n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +f(r)}(Eq. 37)
(43) wherein f(r) is a function of r that satisfies
(44) h.sub.4A .multidot.(g.multidot.r).sup.4 +h.sub.6A .multidot.(g.multidot.r).sup.6 .ltoreq.f(r).ltoreq.h.sub.4B .multidot.(g.multidot.r).sup.4 +h.sub.6B .multidot.(g.multidot.r).sup.6(Eq. 38)
(45) for r in a range of 0.ltoreq.r.ltoreq.r.sub.0 (r.sub.0 : radius of the portion of the rod lenses functioning as a lens) for two groups of refractive index distribution coefficients (n.sub.0, g, h.sub.4A, h.sub.6A) and (n.sub.0, g, h.sub.4B, h.sub.6B) that are in the ranges defined by Eq. 28-Eq. 34.
(46) In the first configuration of the optical imaging system, it is preferable that the radius r.sub.0 of the portion of the rod lenses functioning as a lens is in a range of 0.05 mm.ltoreq.r.sub.0 .ltoreq.0.60 mm. According to this configuration, production and assembly of the rod lenses become easy, and the aberrations of the rod lens array can be kept small.
(47) Since the refractive index distribution at the peripheral portion of the rod lenses can differ considerably from the designed value, this portion often cannot be used for the lens. Also, sometimes the lenses comprise a light-absorbing layer to prevent stray light that may be due to total reflection at the lens side surface. Moreover, depending on the conditions for assembling the rod lens array, sometimes the rod lenses are arranged with a certain distance between each other. Therefore, it is preferable that in the first configuration of the optical imaging system, r.sub.0 /R is in the range 0.5.ltoreq.r.sub.0 /R.ltoreq.1.0, wherein r.sub.0 is the radius of the portion of the rod lenses functioning as a lens and 2R is a distance between the optical axis of two neighboring rod lenses.
(48) In the first configuration of the optical imaging system, it is preferable that Z.sub.0 /P is in the range 0.5&lt;Z.sub.0 /P&lt;1.0, wherein Z.sub.0 is a length of a rod lens and P=2.pi./g is a one-pitch length of the rod lenses. According to this configuration, an erected image can be obtained.
(49) In the first configuration of the optical imaging system, it is preferable that the overlapping degree m that is defined as m=X.sub.0 /2r.sub.0, wherein X.sub.0 is the image radius that one rod lens projects onto the image plane and r.sub.0 is the radius of the portion of the rod lenses functioning as a lens, is in a range of 1.0.ltoreq.m.ltoreq.5.0. If the overlapping degree m is larger than 5.0, the image becomes too dark and the time for scanning etc. becomes long. If the overlapping degree m is smaller than 1.0, periodical irregularities appear in the brightness of the image plane.
(50) In the first configuration of the optical imaging system, it is preferable that a parallel plane transparent substrate is arranged so that the object plane is positioned at a front focal position of the rod lens array. According to this embodiment, the object plane can be set at the front focal position just by pressing the manuscript to the surface of the transparent substrate. In this case, it is preferable that the parallel plane substrate contacts the lens surfaces of the rod lens array. This can be easily realized by adjusting the thickness of the transparent substrate. According to this embodiment, the adjustment of the distance between the rod lens array and the front focal position can be simplified, which makes the assembly of the optical imaging system cheaper.
(51) A second configuration of an optical imaging system for focusing light from an object plane onto an image plane in accordance with the present invention comprises a rod lens array having a plurality of rod lenses with a refractive index distribution in a radial direction that are arranged in two rows so that their optical axes are parallel. The refractive index distribution of the rod lenses can be expressed by
(52) n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +h.sub.4 .multidot.(g.multidot.r).sup.4 +h.sub.6 .multidot.(g.multidot.r).sup.6 }(Eq. 39)
(53) wherein r is a radial distance from an optical axis of the rod lenses, n.sub.0 is the refractive index at the optical axis of the rod lenses, and g, h.sub.4 and h.sub.6 are coefficients of the refractive index distribution. Constants a, b, c, d, and e are given by
(54) a=-10.sup.LA
(55) LA=3.6631-25.192(g.multidot.r.sub.0)+103.73(g.multidot.r.sub.0).sup.2 -170.81(g.multidot.r.sub.0).sup.3                         (Eq. 40)
(56) b=10.sup.LB
(57) LB=3.3489-21.092(g.multidot.r.sub.0)+78.535(g.multidot.r.sub.0).sup.2 -128.31(g.multidot.r.sub.0).sup.3                         (Eq. 41)
(58) c=1                                                        (Eq. 42)
(59) d=10.sup.LD .multidot.(1.7805-0.6275 m-0.064757 m.sup.2)
(60) LD=2.358-22.161(g.multidot.r.sub.0)+84.009(g.multidot.r.sub.0).sup.2 -141.6(g.multidot.r.sub.0).sup.3                          (Eq. 43)
(61) e=10.sup.LE .multidot.10.sup.LE2
(62) LE=5.3197-48.816(g.multidot.r.sub.0)+197.65(g.multidot.r.sub.0).sup.2 -317.05(g.multidot.r.sub.0).sup.3
(63) LE2=0.56302-0.42878 m+0.042574 m.sup.2                     (Eq. 44)
(64) wherein r.sub.0 is the radius of the portion of the rod lenses functioning as a lens, and m is the overlapping degree. The refractive index distribution coefficients h.sub.4 and h.sub.6 are in the ranges defined by
(65) c-d.ltoreq.h.sub.4 .ltoreq.c+d                             (Eq. 45)
(66) and
(67) {(h.sub.4 c)/d}.sup.2 +[{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 46)
(68) According to this second configuration, an optical imaging system can be realized, which comprises a plurality of rod lenses, arranged in an array, that have a suitable refractive index distribution for attaining a high resolving power of at least 12 line-pairs/mm (ca. 600 dpi) if the outer diameter of the lenses is 0.6 mm.
(69) In the second configuration of the optical imaging system, it is preferable that the refractive distribution coefficients h.sub.4 and h.sub.6 are in the ranges defined by
(70) c-d/2.ltoreq.h.sub.4 .ltoreq.c+d/2                         (Eq. 47)
(71) {2(h.sub.4 -c)/d}.sup.2 +[2{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 48)
(72) According to this configuration, an optical imaging system with a more preferable refractive index distribution can be realized.
(73) In the second configuration of the optical imaging system, it is preferable that the refractive index n.sub.0 at the optical axis of the rod lenses is in a range of 1.4.ltoreq.n.sub.0 .ltoreq.1.8.
(74) In the second configuration of the optical imaging system, it is preferable that the product g.multidot.r.sub.0 of the refractive index distribution coefficient g and the radius r.sub.0 of the portion functioning as a lens is in a range of 0.04.ltoreq.g.multidot.r.sub.0 .ltoreq.0.27. If g.multidot.r.sub.0 is smaller than 0.04, the image becomes too dark and the time for scanning etc. becomes long. If g.multidot.r.sub.0 is larger than 0.27, the influence of the image curvature and the astigmatism becomes too large and the resolving power decreases.
(75) In the second configuration of the optical imaging system, it is preferable that the refractive index distribution of the rod lenses is given by
(76) n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +f(r)}(Eq. 49)
(77) wherein f(r) is a function of r that satisfies
(78) h.sub.4A .multidot.(g.multidot.r).sup.4 +h.sub.6A .multidot.(g.multidot.r).sup.6 .ltoreq.f(r).ltoreq.h.sub.4B .multidot.(g.multidot.r).sup.4 +h.sub.6B .multidot.(g.multidot.r).sup.6(Eq. 50)
(79) in a range of 0.ltoreq.r.ltoreq.r.sub.0 (r.sub.0 : radius of the portion of the rod lenses functioning as a lens) for two groups of refractive index distribution coefficients (n.sub.0, g, h.sub.4A, h.sub.6A) and (n.sub.0, g, h.sub.4B, h.sub.6B) that are in the ranges defined by Eq. 40-Eq. 46.
(80) In the second configuration of the optical imaging system, it is preferable that the radius r.sub.0 of the portion of the rod lenses functioning as a lens is in a range of 0.05 mm.ltoreq.r.sub.0 .ltoreq.0.60 mm. According to this configuration, production and assembly of the rod lenses become easy, and the aberrations of the rod lens array can be kept small.
(81) Since the refractive index distribution at the peripheral portion of the rod lenses can differ considerably from the designed value, this portion often cannot be used for the lens. Also, sometimes the lenses comprise a light-absorbing layer to prevent stray light that may be due to total reflection at the lens side surface. Moreover, depending on the conditions for assembling the rod lens array, sometimes the rod lenses are arranged with a certain distance between each other. Therefore, it is preferable that in the first configuration of the optical imaging system, r.sub.0 /R is in the range 0.5.ltoreq.r.sub.0 /R.ltoreq.1.0, wherein r.sub.0 is the radius of the portion of the rod lenses functioning as a lens and 2R is a distance between the optical axis of two neighboring rod lenses.
(82) In the second configuration of the optical imaging system, it is preferable that Z.sub.0 /P is in the range 0.5&lt;Z.sub.0 /P&lt;1.0, wherein Z.sub.0 is a length of a rod lens and P=2.pi./g is a one-pitch length of the rod lenses. According to this configuration, an erected image can be obtained.
(83) In the second configuration of the optical imaging system, it is preferable that the overlapping degree m that is defined as m=X.sub.0 /2r.sub.0, wherein X.sub.0 is the image radius that the rod lenses project onto the image plane and r.sub.0 is the radius of the portion of the rod lenses functioning as a lens, is in a range of 1.0.ltoreq.m.ltoreq.5.0. If the overlapping degree m is larger than 5.0, the image becomes too dark and the time for scanning etc. becomes long. If the overlapping degree m is smaller than 1.0, periodical irregularities appear in the brightness of the image plane.
(84) In the second configuration of the optical imaging system, it is preferable that a parallel plane transparent substrate is arranged so that the object plane is positioned at a front focal position of the rod lens array. According to this embodiment, the object plane can be set at the front focal position just by pressing the manuscript to the surface of the transparent substrate. In this case, it is preferable that the parallel plane substrate contacts the lens surfaces of the rod lens array. This can be easily realized by adjusting the thickness of the transparent substrate. According to this embodiment, the adjustment of the distance between the rod lens array and the front focal position can be simplified, which makes the assembly of the optical imaging system cheaper.

## Description

BRIEF DESCRIPTION OF THE DRAWINGS
FIG. 1 is a perspective view of a rod lens used in the optical imaging system according to a first and a second embodiment of the present invention.
FIG. 2 is a perspective view of an optical imaging system according to the first embodiment of the present invention.
FIG. 3 is a graph of the refractive index distribution of the rod lenses used in the optical imaging system according to the first and the second embodiment of the present invention.
FIG. 4 is a schematic drawing illustrating the image-formation with a rod lens used in the optical imaging system according to the first and the second embodiment of the present invention.
FIG. 5 is a schematic drawing of an image composition by the rod lenses used in the optical imaging system according to the first and the second embodiment of the present invention.
FIG. 6 is a schematic drawing illustrating the measurement point of the MTF values for the optical imaging system according to the first embodiment of the present invention.
FIG. 7 illustrates the "good image range" for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the first and the second embodiment of the present invention.
FIG. 8 illustrates the dependency of the constant a, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the first embodiment of the present invention, upon the dimensionless factor g.multidot.r.sub.0.
FIG. 9 illustrates the dependency of the constant b, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the first embodiment of the present invention, upon the dimensionless factor g.multidot.r.sub.0.
FIG. 10 illustrates the dependency of the constant d, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the first embodiment of the present invention, upon the dimensionless factor g.multidot.r.sub.0.
FIG. 11 illustrates the dependency of the constant e, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the first embodiment of the present invention, upon the dimensionless factor g.multidot.r.sub.0.
FIG. 12 illustrates the dependency of the constants d and e, which govern the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the first embodiment of the present invention, upon the refractive index n.sub.0 at the optical axis of the rod lenses.
FIG. 13 illustrates the dependency of the constant d, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the first embodiment of the present invention, upon the overlapping degree m.
FIG. 14 illustrates the dependency of the constant e, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the first embodiment of the present invention, upon the overlapping degree m.
FIG. 15 illustrates the dependency of the constant b, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the first embodiment of the present invention, upon the overlapping degree m.
FIG. 16 is a sectional drawing of an optical imaging device comprising a parallel plane transparent substrate, in accordance with the first and the second embodiment of the present invention.
FIG. 17 illustrates another way of determining a good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the first and the second embodiment of the present invention.
FIG. 18 is a perspective view of an optical imaging system according to the second embodiment of the present invention.
FIG. 19 is a schematic drawing illustrating the measurement point of the MTF values for the optical imaging system according to the second embodiment of the present invention.
FIG. 20 illustrates the dependency of the constant a, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the second embodiment of the present invention, upon the dimensionless factor g.multidot.r.sub.0.
FIG. 21 illustrates the dependency of the constant b, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the second embodiment of the present invention, upon the dimensionless factor g.multidot.r.sub.0.
FIG. 22 illustrates the dependency of the constant d, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the second embodiment of the present invention, upon the dimensionless factor g.multidot.r.sub.0.
FIG. 23 illustrates the dependency of the constant e, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the second embodiment of the present invention, upon the dimensionless factor g.multidot.r.sub.0.
FIG. 24 illustrates the dependency of the constants d and e, which govern the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the second embodiment of the present invention, upon the refractive index n.sub.0 at the optical axis of the rod lenses.
FIG. 25 illustrates the dependency of the constant d, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the second embodiment of the present invention, upon the overlapping degree m.
FIG. 26 illustrates the dependency of the constant e, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the second embodiment of the present invention, upon the overlapping degree m.
FIG. 27 illustrates the dependency of the constant b, which governs the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 of the rod lenses used in the optical imaging system according to the second embodiment of the present invention, upon the overlapping degree m.
(1) DESCRIPTION OF THE PREFERRED EMBODIMENTS
(2) The following is a more detailed description of the embodiments of the present invention.
(3) First Embodiment
(4) As is shown in FIGS. 1 and 2, a plurality of columnar rod lenses 1 with a refractive index distribution in the radial direction is arranged in one row in a rod lens array 2 for one-to-one imaging with their optical axes 1a in parallel. This optical imaging system focuses light from an object plane 3 onto an image plane 4, the planes being arranged on the two sides of the rod lens array 2.
(5) As is shown in FIG. 3, the refractive index n of the rod lenses 1 underlies a distribution in the radial direction, which can be expressed by
(6) n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +h.sub.4 .multidot.(g.multidot.r).sup.4 +h.sub.6 .multidot.(g.multidot.r).sup.6 }(Eq. 51)
(7) wherein r is a radial distance from an optical axis 1a of the rod lenses 1, n(r) is the refractive index at the radial distance r from the optical axis 1a of the rod lens 1, n.sub.0 is the refractive index at the optical axis 1a of the rod lenses 1 (center refractive index), and g, h.sub.4 and h.sub.6 are coefficients of the refractive index distribution.
(8) To attain erected images as shown in FIG. 4, the ratio Z.sub.0 /P of the length Z.sub.0 of the rod lenses 1 and a one-pitch length P=2.pi./g of the rod lenses 1 has to be in the range 0.5&lt;Z.sub.0 /P&lt;1.0.
(9) The distance L.sub.0 between the edge (lens surface) of the rod lens array 2 and the object plane 3 and the distance L.sub.0 between the edge (lens surface) of the rod lens array 2 and the imaging plane 4 (see FIG. 2) can be expressed by
(10) L.sub.0 =-{1/(n.sub.0 .multidot.g)}.multidot.tan(Z.sub.0 .pi./P).(Eq. 52)
(11) It is preferable that the radius r.sub.0 of the effective rod lens portion, that is the radius of the rod lens portion functioning as a lens, is in a range of 0.05 mm.ltoreq.r.sub.0 .ltoreq.0.60 mm.
(12) Lenses with a small r.sub.0 can attain a high resolution more easily, because the amount of image distortion due to the various aberrations of the rod lenses 1 increases proportionally with the size of the entire lens. On the other hand, rod lenses 1 with an r.sub.0 smaller than 0.05 mm are difficult to produce and to assemble. Also, when the radius r.sub.0 of the effective rod lens portions in the rod lens array 2 is larger than 0.60 mm, the aberration becomes too large.
(13) The realizable value n.sub.0 for the refractive index at the optical axis 1a of the rod lenses 1 (center refractive index) depends on the material for the rod lenses (glass or synthetic resin) and is in the range of 1.4.ltoreq.n.sub.0 .ltoreq.1.8. The brightness of the rod lenses 1 depends on the dimensionless factor g.multidot.r.sub.0 or from the aperture angle indicating the range over which the lenses can accept light. The aperture angle .theta. (.degree.) can be expressed by
(14) .theta.=(n.sub.0 .multidot.g.multidot.r.sub.0)/(.pi./180). (Eq. 53)
(15) It is preferable that the dimensionless factor g.multidot.r.sub.0 is in the range 0.04.ltoreq.g.multidot.r.sub.0 .ltoreq.0.27. If g.multidot.r.sub.0 is smaller than 0.04, the image becomes too dark and the time for scanning etc. becomes long. If g.multidot.r.sub.0 is larger than 0.27, the influence of the image curvature and the astigmatism becomes too large and the resolving power decreases.
(16) The preferable range for g.multidot.r.sub.0, for example for a center refractive index of n.sub.0 =1.60, corresponds to about 4.degree..ltoreq..theta..ltoreq.24.degree..
(17) In an optical imaging system comprising such a rod lens array 2, a compound image is formed by the rod lenses 1 on the image plane 4, as is shown in FIG. 5, so that it is convenient to introduce a dimensionless factor describing the amount of overlap, that is, the so-called "overlapping degree". This overlapping degree m can be expressed as
(18) m=X.sub.0 /2r.sub.0                                        (Eq. 54)
(19) wherein X.sub.0 is the image radius (field of view) that a single rod lens 1 projects onto the image plane 4 and is defined as X.sub.0 =-r.sub.0 /cos(Z.sub.0 .pi./P).
(20) It is preferable that the overlapping degree m of the rod lens array 2 is in the range 1.0.ltoreq.m.ltoreq.5.0. If the overlapping degree m is larger than 5.0, the image becomes too dark and the time for scanning etc. becomes long. If the overlapping degree m is smaller than 1.0, periodical irregularities appear in the brightness of the image plane 4.
(21) It is very desirable to match the distance 2R between the optical axes of neighboring rod lenses 1 with 2r.sub.0 (diameter of the effective lens portion of the rod lenses 1), since then the largest amount of light can be focused onto the image. However, since the refractive index distribution at the peripheral portion of the rod lenses 1 can differ considerably from the designed value, this portion can often not be used for the lens. Also, sometimes the lenses comprise a light-absorbing layer to prevent stray light due to total reflection at the lens side surface. Moreover, depending on the conditions for assembling the rod lens array 2, sometimes the rod lenses 1 are arranged with a certain distance between each other. Considering the above circumstances, the ratio r.sub.0 /R is set in the range of 0.5.ltoreq.r.sub.0 /R.ltoreq.1.0.
(22) When developing the present invention, the inventors took the standard for "high resolution" to mean "a value of at least 50% for the MTF of a 24 line-pairs/mm pattern on a center line of a rod lens array 2 comprising a plurality of rod lenses 1, which have an effective lens portion radius r.sub.0 of 0.15 mm and are arranged in one row so that their optical axes la are parallel", and determined the refractive index distribution coefficients h.sub.4 and h.sub.6 that fulfill this standard.
(23) To be specific, a rod lens array 2 with the above configuration was designed. Ray tracing was performed taking the perpendicular projection of point A as indicated in FIG. 6 onto the object plane for the light source. The MTF values of a 24 line-pairs/mm pattern were calculated for the X direction and for the Y direction, and the smaller value was taken as the MTF value for the rod lens array 2. The optical design software "Oslo Six" by Sinclair Optics (US) was used for the ray tracing. Then, for a rod lens array 2 with parameters as shown in Table 1, a range of the refractive index distribution coefficients h.sub.4 and h.sub.6 for which the MTF value of a 24 line-pairs/mm pattern is at least 50% was determined. This range is called "good image range" of the refractive index distribution coefficients h.sub.4 and h.sub.6 below. The wavelength .lambda. of the light for the calculation of the MTF value was taken to be 587.6 nm. The upper limit of the resolving power due to diffraction is sufficiently larger than necessary for this good image range. Consequently, in the wavelength region where the rod lens array is normally used (about 300-2000 nm), the same good image range can be applied regardless of the wavelength.
(24)  TABLE 1  ______________________________________  g r0 .theta.  Z.sub.0  L.sub.0  n.sub.0 (mm.sup.-1)  (mm) g .multidot. r.sub.0  (.degree.)  (mm) (mm) m  ______________________________________  A1 1.60 0.29089 0.15 0.04363  4 13.140  6.0675  1.50  A2 1.60 0.43633 0.15 0.06545  6 8.758 4.0506  1.50  A3 1.60 0.65450 0.15 0.09817  9 5.838 2.7023  1.50  A4 1.60 0.87266 0.15 0.13090  12 4.379 2.0253  1.50  A5 1.60 1.09083 0.15 0.16362  15 3.503 1.6208  1.50  A6 1.60 1.30900 0.15 0.19635  18 2.919 1.3511  1.50  A7 1.60 1.74533 0.15 0.26180  24 2.189 1.0141  1.50  B1 1.40 0.87266 0.15 0.13090  10.5 4.379 2.3147  1.50  B2 1.60 0.87266 0.15 0.13090  12 4.379 2.0253  1.50  B3 1.80 0.87266 0.15 0.13090  13.5 4.379 1.8003  1.50  C1 1.60 0.87266 0.15 0.13090  12 4.800 1.2405  1.00  C2 1.60 0.87266 0.15 0.13090  12 4.379 2.0253  1.50  C3 1.60 0.87266 0.15 0.13090  12 4.179 2.7743  2.00  C4 1.60 0.87266 0.15 0.13090  12 3.984 4.2345  3.00  C5 1.60 0.87266 0.15 0.13090  12 3.887 5.6890  4.00  C6 1.60 0.87266 0.15 0.13090  12 3.830 7.1130  5.00  ______________________________________
(25) Under any of the conditions shown in Table 1, the good image range can be drawn as a narrow ellipse in a Cartesian coordinate system having h.sub.4 as the X-axis and h.sub.6 as the Y-axis, as shown in FIG. 7. This good image range can be expressed by
(26) c-d.ltoreq.h.sub.4 .ltoreq.c+d                             (Eq. 55)
(27) {(h.sub.4 -c)/d}.sup.2 +[{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1                                                 (Eq. 56)
(28) wherein a is the slope of the central axis, b is the intercept of the central axis with the h.sub.6 -axis, c is the h.sub.4 -coordinate of the center of the central axis, d is the half width of the range spanned by the ellipse in the h.sub.4 -direction, e is the half width of the ellipse in the h.sub.6 -direction at its central h.sub.4 -value.
(29) The following is a discussion of how changes of the dimensionless factor g.multidot.r.sub.0, the refractive index n.sub.0 at the optical axis 1a of the rod lenses 1 (central refractive index), and the overlapping degree m influence these constants a, b, c, d, and e.
(30) 1 Influence of a Change of g.multidot.r.sub.0
(31) FIGS. 8 to 11 show the dependency of the constants a, b, c, d and e on the dimensionless factor g.multidot.r.sub.0 under the conditions A1-A7 in Table 1 (i.e., the refractive index n.sub.0 =1.60 at the optical axis 1a of the rod lenses 1 (central refractive index), a radius r.sub.0 =0.15 mm of the effective lens portion, and an overlapping degree m=1.50). The constant c has the constant value 1.
(32) From FIGS. 8 to 11, the constants a, b, d, and e can be expressed as polynomials of the dimensionless factor g.multidot.r.sub.0 :
(33) log(-a)=3.632-24.54(g.multidot.r.sub.0)+102.4(g.multidot.r.sub.0).sup.2 -172.8(g.multidot.r.sub.0).sup.3                          (Eq. 57)
(34) log(b)=3.729-28.78(g.multidot.r.sub.0)+131.4(g.multidot.r.sub.0).sup.2 -238.6(g.multidot.r.sub.0).sup.3                          (Eq. 58)
(35) log(d)=2.216-18.01(g.multidot.r.sub.0)+53.51(g.multidot.r.sub.0).sup.2 -73.59(g.multidot.r.sub.0).sup.3                          (Eq. 59)
(36) log(e)=5.327-47.81(g.multidot.r.sub.0)+197.7(g.multidot.r.sub.0).sup.2 -334.2(g.multidot.r.sub.0).sup.3                          (Eq. 60)
(37) In Eqs. 57 to 60, "log" means the common logarithm with a base of 10.
(38) 2 Influence of a Change of n.sub.0
(39) FIG. 12 shows the dependency of the constants d and e on the refractive index n.sub.0 at the optical axis 1a of the rod lenses 1 (central refractive index) under the conditions B1-B3 in Table 1 (i.e., a dimensionless factor g.multidot.r.sub.0 =0.13090, a radius r.sub.0 =0.15 mm of the effective lens portion, and an overlapping degree m=1.50). The constants a, b, and c have the constant values a=-68, b=+52, c=+1. FIG. 12 shows the values of d and e as normalized values with d.sub.0 and e.sub.0 indicating the d and e for n.sub.0 =1.60. It can be seen from FIG. 12 that d and e are constant even when n.sub.0 is varied.
(40) 3 Influence of a Change of m
(41) FIGS. 13 and 14 show the dependency of the constants d and e on the overlapping degree m under the conditions C1-C6 in Table 1 (i.e., a dimensionless factor g.multidot.r.sub.0 =0.13090, an aperture angle .theta.=12.degree., a refractive index n.sub.0 =1.60 at the optical axis 1a of the rod lenses 1 (central refractive index), a radius r.sub.0 =0.15 mm of the effective lens portion). The constants a and c have the constant value a=-68 and c=+1. FIG. 15 shows the values of b as normalized values with bo indicating the b for m=1.5. It can be seen from FIG. 15 that b is almost constant even when m is varied. Moreover, as can be seen from FIGS. 13 and 14, the normalized values of d and e become smaller when m becomes large, so that the good image range shrinks.
(42) Based on FIGS. 13 and 14, the constants d and e can be expressed by
(43) d/d.sub.0 =1.789-0.6063 m+0.06225 m.sup.2                  (Eq. 61)
(44) and
(45) log(e/e.sub.0)=0.2460-0.1669 m+0.00056 m.sup.2             (Eq. 62)
(46) wherein d.sub.0 and e.sub.0 are the d and e for m=1.50.
(47) To sum up the results of 1, 2 and 3, the constants a, b, c, d, and e, which govern the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 for a radius r.sub.0 =0.15 mm of the effective lens portion, can be expressed using the dimensionless factor g.multidot.r.sub.0 and the overlapping degree m:
(48) a=-10.sup.LA
(49) LA=3.632-24.54(g.multidot.r.sub.0)+102.4(g.multidot.r.sub.0).sup.2 -172.8(g.multidot.r.sub.0).sup.3                          (Eq. 63)
(50) b=10.sup.LB
(51) LB=3.729-28.78(g.multidot.r.sub.0)+131.4(g.multidot.r.sub.0).sup.2 -238.6(g.multidot.r.sub.0).sup.3                          (Eq. 64)
(52) c=1                                                        (Eq. 65)
(53) d=10.sup.LD .multidot.(1.789-0.6063 m+0.06225 m.sup.2)
(54) LD=2.216-18.01(g.multidot.r.sub.0)+53.51(g.multidot.r.sub.0).sup.2 -73.59(g.multidot.r.sub.0).sup.3                          (Eq. 66)
(55) e=10.sup.LE .multidot.10.sup.LE2
(56) LE=5.327-47.81(g.multidot.r.sub.0)+197.7(g.multidot.r.sub.0).sup.2 -334.2(g.multidot.r.sub.0).sup.3
(57) LE2=0.2460-0.1669 m+0.00056 m.sup.2                        (Eq. 67)
(58) If the radius r.sub.0 of the effective lens portion of the rod lenses 1 takes a value other than 15 mm, the amount of image distortion resulting from all aberrations of the rod lenses 1 increases proportionally to r.sub.0, so that the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 defined by Eqs. 55, 56, and 63 to 67 generally describes the following ranges:
(59) r.sub.0 =0.05 mm: MTF for a 72 line-pairs/mm pattern is greater than 50%
(60) r.sub.0 =0.30 mm: MTF for a 12 line-pairs/mm pattern is greater than 50%
(61) r.sub.0 =0.60 mm: MTF for a 6 line-pairs/mm pattern is greater than 50%
(62) In this embodiment, it is preferable that a transparent substrate 5 with a parallel plane surface (cover glass) is arranged in a manner that the object plane 3 is located at the front focal position of the rod lens array 2, as shown in FIG. 16(a). With this configuration, the object plane 3 can be set at the front focal position just by pressing the manuscript to the surface of the transparent substrate 5. Moreover, it is preferable that the parallel plane transparent substrate (cover glass) 5 contacts the lens surface of the rod lens array 2, as shown in FIG. 16(b). This can be easily realized by adjusting the thickness of the transparent substrate (cover glass) 5. According to this embodiment, the adjustment of the distance between the rod lens array 2 and the front focal position can be simplified, which makes the assembly of the optical imaging system cheaper.
(63) Moreover, in this embodiment, the good image range is defined by Eqs. 55 and 56, but an even better image range can be achieved by defining it with
(64) c-d/2.ltoreq.h.sub.4 .ltoreq.c+d/2                         (Eq. 68)
(65) {2(h.sub.4 -c)/d}.sup.2 +[2{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 69)
(66) Moreover, in this embodiment, the refractive index distribution of the rod lenses 1 is expressed by Eq. 51. However, it is not limited to such a distribution. For example, assuming that the secondary refractive distribution coefficient g, which governs the refractive power near the optical axis, stays the same, the refractive index distribution of the rod lenses 1 can be generally expressed by
(67) n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +f(r)}(Eq. 70)
(68) wherein f(r) is a function of r.
(69) When the refractive index distribution can be expressed by the general Eq. 70, and f(r) satisfies
(70) h.sub.4A .multidot.(g.multidot.r).sup.4 +h.sub.6A .multidot.(g.multidot.r).sup.6 .ltoreq.f(r).ltoreq.h.sub.4B .multidot.(g.multidot.r).sup.4 +h.sub.6B .multidot.(g.multidot.r).sup.6(Eq. 71)
(71) for r in a range of 0.ltoreq.r.ltoreq.r.sub.0 for two groups of refractive index distribution coefficients (n.sub.0, g, h.sub.4A, h.sub.6A) and (n.sub.0, g, h.sub.4B, h.sub.6B) that are in the ranges defined by Eqs. 55, 56, and 63 to 67, as shown in FIG. 17, then a "good image range" can be attained for the refractive index distribution.
(72) Second Embodiment
(73) As is shown in FIGS. 1 and 18, in this embodiment, a plurality of acolumnar rod lenses 1 with a refractive index distribution in the radial direction are arranged in two rows in a rod lens array 2 for one-to-one imaging with their optical axes 1a in parallel. This optical imaging system focuses light from an object plane 3 onto an image plane 4, the planes being arranged on the two sides of the rod lens array 2.
(74) As is shown in FIG. 3, the refractive index n of the rod lenses 1 underlies a distribution in the radial direction, which can be expressed by
(75) n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +h.sub.4 .multidot.(g.multidot.r).sup.4 +h.sub.6 .multidot.(g.multidot.r).sup.6 }(Eq. 72)
(76) wherein r is a radial distance from an optical axis 1a of the rod lenses 1, n(r) is the refractive index at the radial distance r from the optical axis 1a of the rod lens 1, n.sub.0 is the refractive index at the optical axis 1a of the rod lenses 1 (center refractive index), and g, h.sub.4 and h.sub.6 are coefficients of the refractive index distribution.
(77) To attain erected images as shown in FIG. 4, the ratio Z.sub.0 /P of the length Z.sub.0 of the rod lenses 1 and a one-pitch length P=2.pi./g of the rod lenses 1 has to be in the range 0.5&lt;Z.sub.0 /P&lt;1.0.
(78) The distance L.sub.0 between the edge (rlens surface) of the rod lens array 2 and the object plane 3 and the distance L.sub.0 between the edge (lens surface) of the rod lens array 2 and the imaging plane 4 (see FIG. 18) can be expressed by
(79) L.sub.0 =-{1/(n.sub.0 g)}.multidot.tan(Z.sub.0 .pi./P).    (Eq. 73)
(80) It is preferable that the radius r.sub.0 of the effective rod lens portion, that is the radius of the rod lens 1 functioning as a lens is in a range of 0.05 mm .ltoreq.r.sub.0 .ltoreq.0.60 mm.
(81) Lenses with a small r.sub.0 can attain a high resolution more easily, because the amount of image distortion due to the various aberrations of the rod lenses 1 increases proportionally with the size of the entire lens. On the other hand, rod lenses 1 with an r.sub.0 smaller than 0.05 mm are difficult to produce and to assemble. Also, when the radius r.sub.0 of the effective rod lens portions in the rod lens array 2 is larger than 0.60 mm, the aberration becomes too large.
(82) The realizable value n.sub.0 for the refractive index at the optical axis 1a of the rod lenses 1 (center refractive index) depends on the material for the rod lenses (glass or synthetic resin) and is in the range of 1.4.ltoreq.n.sub.0 .ltoreq.1.8. The brightness of the rod lenses 1 depends on the dimensionless factor g.multidot.r.sub.0 or from the aperture angle indicating the range over which the lenses can accept light. The aperture angle .theta. (.degree.) can be expressed by
(83) .theta.=(n.sub.0 .multidot.g.multidot.r.sub.0)/(.pi./180). (Eq. 74)
(84) It is preferable that the dimensionless factor g.multidot.r.sub.0 is in the range 0.04.ltoreq.g.multidot.r.sub.0 .ltoreq.0.27. If g.multidot.r.sub.0 is smaller than 0.04, the image becomes too dark and the time for scanning etc. becomes long. If g.multidot.r.sub.0 is larger than 0.27, the influence of the image curvature and the astigmatism becomes too large and the resolving power decreases.
(85) The preferable range for g.multidot.r.sub.0, for example for a center refractive index of n.sub.0 =1.60, corresponds to about 4.degree..ltoreq..theta..ltoreq.24.degree..
(86) In an optical imaging system comprising such a rod lens array 2, a compound image is formed by the rod lenses 1 on the image plane 4, as is shown in FIG. 5, so that it is convenient to introduce a dimensionless factor describing the amount of overlap, that is, the so-called "overlapping degree". This overlapping degree m can be expressed as
(87) m=X.sub.0 /2r.sub.0                                        (Eq. 75)
(88) wherein X.sub.0 is the image radius (field of view) that a single rod lens 1 projects onto the image plane 4, which is defined as X.sub.0 =-r.sub.0 /cos(Z.sub.0 .pi./P).
(89) It is preferable that the overlapping degree m of the rod lens array 2 is in the range 1.0.ltoreq.m.ltoreq.5.0. If the overlapping degree m is larger than 5.0, the image becomes too dark and the time for scanning etc. becomes long. If the overlapping degree m is smaller than 1.0, periodical irregularities appear in the brightness of the image plane 4.
(90) It is very desirable to match the distance 2R between the optical axes of neighboring rod lenses 1 with 2 r.sub.0 (diameter of the effective lens portion of the rod lenses 1), since then the largest amount of light can be focused on the image. However, since the refractive index distribution at the peripheral portion of the rod lenses 1 can differ considerably from the designed value, this portion can often not be used for the lens. Also, sometimes the lenses comprise a light-absorbing layer to prevent stray light due to total reflection at the lens side surface. Moreover, depending on the conditions for assembling the rod lens array 2, sometimes the rod lenses 1 are arranged with a certain distance between each other. Considering the above circumstances, the ratio r.sub.0 /R is set in the range of 0.5.ltoreq.r.sub.0 /R.ltoreq.10.
(91) When developing the present invention, the inventors took the standard for "high resolution" to mean "a value of at least 50% for the MTF of a 24 line-pairs/mm pattern on a center line of a rod lens array 2 comprising a plurality of rod lenses 1, which have an effective lens portion radius r.sub.0 of 0.15 mm and are arranged in two rows so that their optical axes 1a are parallel", and determined the refractive index distribution coefficients h.sub.4 and h.sub.6 that fulfill this standard.
(92) To be specific, a rod lens array 2 with the above configuration was designed. Ray tracing was performed taking the perpendicular projection of a point B as indicated in FIG. 19 onto the object plane for the light source. The MTF values of a 24 line-pairs/mm pattern were calculated for the X direction and for the Y direction, and the smaller value was taken as the MTF value for the rod lens array 2. The optical design software "Oslo Six" by Sinclair Optics (US) was used for the ray tracing. Then, for a rod lens array 2 with parameters as shown in Table 1, a range of the refractive index distribution coefficients h.sub.4 and h.sub.6 for which the MTF value of a 24 line-pairs/mm pattern is at least 50% was determined. This range is called "good image range" of the refractive index distribution coefficients h.sub.4 and h.sub.6 below.
(93) Under any of the conditions shown in Table 1, the good image range can be drawn as a narrow ellipse in a Cartesian coordinate system having h.sub.4 as the X-axis and h.sub.6 as the Y-axis, as shown in FIG. 7. This good image range can be expressed by
(94) c-d.ltoreq.h.sub.4 .ltoreq.c+d                             (Eq. 76)
(95) {(h.sub.4 -c)/d}.sup.2 +[{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1                                                 (Eq. 77)
(96) wherein a is the slope of the central axis, b is the intercept of the central axis with the h.sub.6 -axis, c is the h.sub.4 -coordinate of the center of the central axis, d is the half width of the range spanned by the ellipse in the h.sub.4 -direction, e is the half width of the ellipse in the h.sub.6 -direction at its central h.sub.4 -value.
(97) The following is a discussion of how changes of the dimensionless factor g.multidot.r.sub.0, the refractive index n.sub.0 at the optical axis 1a of the rod lenses 1 (central refractive index), and the overlapping degree m influence these constants a, b, c, d, and e.
(98) 4 Influence of a Change of g.multidot.r.sub.0
(99) FIGS. 20 to 23 show the dependency of the constants a, b, c, d and e upon the dimensionless factor g.multidot.r.sub.0 under the conditions A1-A7 in Table 1 (i.e., the refractive index n.sub.0 =1.60 at the optical axis 1a of the rod lenses 1 (central refractive index), a radius r.sub.0 =0.15 mm of the effective lens portion, and an overlapping degree m=1.50). The constant c has the constant value 1.
(100) From FIGS. 20 to 23, the constants a, b, d, and e can be expressed as polynomials of the dimensionless factor g.multidot.r.sub.0 :
(101) log(-a)=3.6631-25.192(g.multidot.r.sub.0)+103.73(g.multidot.r.sub.0).sup.2 -170.81(g.multidot.r.sub.0).sup.3                         (Eq. 78)
(102) log(b)=3.3489-21.092(g.multidot.r.sub.0)+78.535(g.multidot.r.sub.0).sup.2 -128.31(g.multidot.r.sub.0).sup.3                         (Eq. 79)
(103) log(d)=2.358-22.161(g.multidot.r.sub.0)+84.009(g.multidot.r.sub.0).sup.2 -141.6(g.multidot.r.sub.0).sup.3                          (Eq. 80)
(104) log(e)=5.3197-48.816(g.multidot.r.sub.0)+197.65(g.multidot.r.sub.0).sup.2 -317.05(g.multidot.r.sub.0).sup.3                         (Eq. 81)
(105) In Eqs. 78 to 81, "log" means the common logarithm with a base of 10.
(106) 5 Influence of a Change of n.sub.0
(107) FIG. 24 shows the dependency of the constants d and e on the refractive index n.sub.0 at the optical axis 1a of the rod lenses 1 (central refractive index) under the conditions B1-B3 in Table 1 (i.e., a dimensionless factor g.multidot.r.sub.0 =0.13090, a radius r.sub.0 =0.15 mm of the effective lens portion, and an overlapping degree m=1.50). The constants a, b, and c had the constant values a=-60, b=+46, c=+1. FIG. 24 shows the values of d and e as normalized values with d.sub.0 and e.sub.0 indicating the d and e for n.sub.0 =1.6. It can be seen from FIG. 24 that d and e are constant even when n.sub.0 is varied.
(108) 6 Influence of a Change of m
(109) FIGS. 25 and 26 show the dependency of the constants d and e on the overlapping degree m under the conditions C1-C6 in Table 1 (i.e., a dimensionless factor g.multidot.r.sub.0 =0.13090, an aperture angle .theta.=12.degree., a refractive index n.sub.0 =1.60 at the optical axis 1a of the rod lenses 1 (central refractive index), a radius r.sub.0 =0.15 mm of the effective lens portion). The constants a and c have the constant value a=-60 and c=+1. FIG. 27 shows the values of b as normalized values with b.sub.0 indicating the b for m=1.5. It can be seen from FIG. 27 that b is almost constant even when m is varied. Moreover, as can be seen from FIGS. 25 and 26, the normalized values of d and e become smaller when m becomes large, so that the good image range shrinks.
(110) Based on FIGS. 25 and 26, the constants d and e can be expressed by
(111) d/d.sub.0 =1.7805-0.6275 m-0.064757 m.sup.2                (Eq. 82)
(112) and
(113) log(e/e.sub.0)=0.56302-0.42878 m+0.042574 m.sup.2          (Eq. 83)
(114) wherein d.sub.0 and e.sub.0 are the d and e for m=1.50.
(115) To sum up the results of 4, 5 and 6, the constants a, b, c, d, and e, which govern the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 for a radius r.sub.0 =0.15 mm of the effective lens portion, can be expressed using the dimensionless factor g.multidot.r.sub.0 and the overlapping degree m:
(116) a=-10.sup.LA
(117) LA=3.6631-25.192(g.multidot.r.sub.0)+103.73(g.multidot.r.sub.0).sup.2 -170.81(g.multidot.r.sub.0).sup.3                         (Eq. 84)
(118) b=10.sup.LB
(119) LB=3.3489-21.092(g.multidot.r.sub.0)+78.535(g.multidot.r.sub.0).sup.2 -128.31(g.multidot.r.sub.0).sup.3                         (Eq. 85)
(120) c=1                                                        (Eq. 86)
(121) d=10.sup.LD .multidot.(1.7805-0.6275 m-0.064757 m.sup.2)
(122) LD=2.358-22.161(g.multidot.r.sub.0)+84.009(g.multidot.r.sub.0).sup.2 -141.6(g.multidot.r.sub.0).sup.3                          (Eq. 87)
(123) e=10.sup.LE .multidot.10.sup.LE2
(124) LE=5.3197-48.816(g.multidot.r.sub.0)+197.65(g.multidot.r.sub.0).sup.2 -317.05(g.multidot.r.sub.0).sup.3
(125) LE2=0.56302-0.42878 m+0.042574 m.sup.2                     (Eq. 88)
(126) If the radius r.sub.0 of the effective lens portion of the rod lenses 1 takes a value other than 15 mm, the amount of image distortion resulting from all aberrations of the rod lenses 1 increases proportionally to r.sub.0, so that the good image range for the refractive index distribution coefficients h.sub.4 and h.sub.6 defined by Eqs. 76, 77, and 84 to 88 generally describes the following ranges:
(127) r.sub.0 =0.05 mm: MTF for a 72 line-pairs/mm pattern is greater than 50%
(128) r.sub.0 =0.30 mm: MTF for a 12 line-pairs/mm pattern is greater than 50%
(129) r.sub.0 =0.60 mm: MTF for a 6 line-pairs/mm pattern is greater than 50%
(130) In this embodiment, it is preferable that a transparent substrate (cover glass) 5 with a parallel plane surface is arranged in a manner that the object plane 3 is located at the front focal position of the rod lens array 2, as shown in FIG. 16(a). With this configuration, the object plane 3 can be set at the front focal position just by pressing the manuscript to the surface of the transparent substrate 5. Moreover, it is preferable that the parallel plane transparent substrate (cover glass) 5 contacts the lens surface of the rod lens array 2, as shown in FIG. 16(b). This can be easily realized by adjusting the thickness of the transparent substrate (cover glass) 5. According to this embodiment, the adjustment of the distance between the rod lens array 2 and the front focal position can be simplified, which makes the assembly of the optical imaging system cheaper.
(131) Moreover, in this embodiment, the good image range is defined by Eqs. 76 and 77, but an even better image range can be achieved by defining it with
(132) c-d/2.ltoreq.h.sub.4 .ltoreq.c+d/2                         (Eq. 89)
(133) {2(h.sub.4 -c)/d}.sup.2 +[2{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 90)
(134) Moreover, in this embodiment, the refractive index distribution of the rod lenses 1 is expressed by Eq. 72. However, it is not limited to such a distribution. For example, assuming that the secondary refractive distribution coefficient g, which governs the refractive power near the optical axis, stays the same, the refractive index distribution of the rod lenses 1 can be generally expressed by
(135) n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +f(r)}(Eq. 91)
(136) wherein f(r) is a function of r.
(137) When the refractive index distribution can be expressed by the general Eq. 91, and f(r) satisfies
(138) h.sub.4A .multidot.(g.multidot.r).sup.4 +h.sub.6A .multidot.(g.multidot.r).sup.6 .ltoreq.f(r).ltoreq.h.sub.4B .multidot.(g.multidot.r).sup.4 +h.sub.6B .multidot.(g.multidot.r).sup.6(Eq. 92)
(139) in a range of 0.ltoreq.r.ltoreq.r.sub.0 for two groups of refractive index distribution coefficients (n.sub.0, g, h.sub.4A, h.sub.6A) and (n.sub.0, g, h.sub.4B, h.sub.6B) that are in the ranges defined by Eqs. 76, 77, and 84 to 88, as shown in FIG. 17, then a "good image range" can be attained for the refractive index distribution.
(140) The invention may be embodied in other specific forms without departing from the spirit or essential characteristics thereof. The embodiments disclosed in this application are to be considered in all respects as illustrative and not restrictive, the scope of the invention being indicated by the appended claims rather than by the foregoing description, all changes that come within the meaning and range of equivalency of the claims are intended to be embraced therein.

## Claims

1. An optical imaging system for focusing light from an object plane onto an image plane, comprising:
a rod lens array having a plurality of rod lenses with a refractive index distribution in a radial direction that are arranged in one row so that their optical axes are parallel;
wherein the refractive index distribution of said rod lenses can be expressed by
n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +h.sub.4 .multidot.(g.multidot.r).sup.4 +h.sub.6 .multidot.(g.multidot.r).sup.6 }(Eq. 1)
wherein r is a radial distance from an optical axis of said rod lenses, n.sub.0 is a refractive index at the optical axis of said rod lenses, and g, h.sub.4 and h.sub.6 are coefficients of the refractive index distribution;
constants a, b, c, d, and e are given by
a=-10.sup.LA
LA=3.632-24.54(g.multidot.r.sub.0)+102.4(g.multidot.r.sub.0).sup.2 -172.8(g.multidot.r.sub.0).sup.3                          (Eq. 2)
b=10.sup.LB
LB=3.729-28.78(g.multidot.r.sub.0)+131.4(g.multidot.r.sub.0).sup.2 -238.6(g.multidot.r.sub.0).sup.3                          (Eq. 3)
c=1                                                        (Eq. 4)
d=10.sup.LD .multidot.(1.789-0.6063 m+0.06225 m.sup.2)
LD=2.216-18.01(g.multidot.r.sub.0)+53.51(g.multidot.r.sub.0).sup.2 -73.59(g.multidot.r.sub.0).sup.3                          (Eq. 5)
e=10.sup.LE .multidot.10.sup.LE2
LE=5.327-47.81(g.multidot.r.sub.0)+197.7(g.multidot.r.sub.0).sup.2 -334.2(g.multidot.r.sub.0).sup.3
LE2=0.2460-0.1669 m+0.00056 m.sup.2                        (Eq. 6)
wherein r.sub.0 is a radius of a portion of said rod lenses functioning as a lens, and m is an overlapping degree; and
the refractive index distribution coefficients h.sub.4 and h.sub.6 are in ranges defined by
c-d.ltoreq.h.sub.4 .ltoreq.c+d                             (Eq. 7)
{(h.sub.4 -c)/d}.sup.2 +[{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 8)
2. The optical imaging system of claim 1, wherein the refractive distribution coefficients h.sub.4 and h.sub.6 are in ranges defined by
c-d/2.ltoreq.h.sub.4 .ltoreq.c+d/2                         (Eq. 9)
{2(h.sub.4 -c)/d}.sup.2 +[2{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 10)
3. The optical imaging system of claim 1, wherein the refractive index n.sub.0 at the optical axis of the rod lenses is in a range of 1.4.ltoreq.n.sub.0 .ltoreq.1.8.
4. The optical imaging system of claim 1, wherein a product g.multidot.r.sub.0 of the refractive index distribution coefficient g and the radius r.sub.0 of the portion of said rod lenses functioning as a lens is in a range of 0.04.ltoreq.g.multidot.r.sub.0 .ltoreq.0.27.
5. The optical imaging system of claim 1, wherein the refractive index distribution of the rod lenses is given by
n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +f(r)}(Eq. 11)
wherein f(r) is a function of r that satisfies
h.sub.4A .multidot.(g.multidot.r).sup.4 +h.sub.6A .multidot.(g.multidot.r).sup.6 .ltoreq.f(r).ltoreq.h.sub.4B .multidot.(g.multidot.r).sup.4 +h.sub.6B .multidot.(g.multidot.r).sup.6(Eq. 12)
for r in a range of 0.ltoreq.r.ltoreq.r.sub.0 (r.sub.0 : radius of the portion of said rod lenses functioning as a lens) for two groups of refractive index distribution coefficients (n.sub.0, g, h.sub.4A, h.sub.6A) and (n.sub.0, g, h.sub.4B, h.sub.6B) that are in the ranges defined by Eq. 2-Eq. 8.
6. The optical imaging system of claim 1, wherein the radius r.sub.0 of the portion of said rod lenses functioning as a lens is in a range of 0.05 mm.ltoreq.r.sub.0 .ltoreq.0.60 mm.
7. The optical imaging system of claim 1, wherein r.sub.0 /R is in the range 0.5.ltoreq.r.sub.0 /R.ltoreq.1.0, wherein r.sub.0 is the radius of the portion of said rod lenses functioning as a lens and 2R is a distance between the optical axis of two neighboring rod lenses.
8. The optical imaging system of claim 1, wherein Z.sub.0 /P is in the range 0.5&lt;Z.sub.0 /P&lt;1.0, wherein Z.sub.0 is a length of a rod lens and P=2.pi./g is a one-pitch length of said rod lenses.
9. The optical imaging system of claim 1, wherein the overlapping degree m that is defined as m=X.sub.0 /2r.sub.0, wherein X.sub.0 is an image radius that said rod lenses project onto the image plane and r.sub.0 is the radius of the portion of said rod lenses functioning as a lens, is in a range of 1.0.ltoreq.m.ltoreq.5.0.
10. The optical imaging system of claim 1, wherein a parallel plane transparent substrate is arranged so that the object plane is positioned at a front focal position of the rod lens array.
11. The optical imaging system of claim 10, wherein the parallel plane substrate contacts lens surfaces of the rod lens array.
12. An optical imaging system for focusing light from an object plane onto an image plane, comprising:
a rod lens array having a plurality of rod lenses with a refractive index distribution in a radial direction that are arranged in two rows so that their optical axes are parallel;
wherein the refractive index distribution of said rod lenses can be expressed by
n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +h.sub.4 .multidot.(g.multidot.r).sup.4 +h.sub.6 .multidot.(g.multidot.r).sup.6 }(Eq. 13)
wherein r is a radial distance from an optical axis of said rod lenses, n.sub.0 is a refractive index at the optical axis of said rod lenses, and g, h.sub.4 and h.sub.6 are coefficients of the refractive index distribution;
constants a, b, c, d, and e are given by
a=-10.sup.LA
LA=3.6631-25.192(g.multidot.r.sub.0)+103.73(g.multidot.r.sub.0).sup.2 -170.81(g.multidot.r.sub.0).sup.3                         (Eq. 14)
b=10.sup.LB
LB=3.3489-21.092(g.multidot.r.sub.0)+78.535(g.multidot.r.sub.0).sup.2 -128.31(g.multidot.r.sub.0).sup.3                         (Eq. 15)
c=1                                                        (Eq. 16)
d=10.sup.LD .multidot.(1.7805-0.6275 m-0.064757 m.sup.2)
LD=2.358-22.161(g.multidot.r.sub.0)+84.009(g.multidot.r.sub.0).sup.2 -141.6(g.multidot.r.sub.0).sup.3                          (Eq. 17)
e=10.sup.LE .multidot.10.sup.LE2
LE=5.3197-48.816(g.multidot.r.sub.0)+197.65(g.multidot.r.sub.0).sup.2 -317.05(g.multidot.r.sub.0).sup.3
LE2=0.56302-0.42878 m+0.042574 m.sup.2                     (Eq. 18)
wherein r.sub.0 is a radius of a portion of said rod lenses functioning as a lens, and m is the overlapping degree; and
the refractive index distribution coefficients h.sub.4 and h.sub.6 are in the ranges defined by
c-d.ltoreq.h.sub.4 .ltoreq.c+d                             (Eq. 19)
and
{(h.sub.4 -c)/d}.sup.2 +[{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 20)
13. The optical imaging system of claim 12, wherein the refractive distribution coefficients h.sub.4 and h.sub.6 are in the ranges defined by
c-d/2.ltoreq.h.sub.4 .ltoreq.c+d/2                         (Eq. 21)
{2 (h.sub.4 -c)/d}.sup.2 +[2{h.sub.6 -(a.multidot.h.sub.4 +b)}/e].sup.2 .ltoreq.1.                                                (Eq. 22)
14. The optical imaging system of claim 12, wherein the refractive index n.sub.0 at the optical axis of the rod lenses is in a range of 1.4.ltoreq.n.sub.0 .ltoreq.1.8.
15. The optical imaging system of claim 12, wherein a product g.multidot.r.sub.0 of the refractive index distribution coefficient g and the radius r.sub.0 of the portion functioning as a lens is in a range of 0.04.ltoreq.g.multidot.r.sub.0 .ltoreq.0.27.
16. The optical imaging system of claim 12, wherein the refractive index distribution of the rod lenses is given by
n(r).sup.2 =n.sub.0.sup.2 .multidot.{1-(g.multidot.r).sup.2 +f(r)}(Eq. 23)
wherein f(r) is a function of r that satisfies
h.sub.4A .multidot.(g.multidot.r).sup.4 +h.sub.6A .multidot.(g.multidot.r).sup.6 .ltoreq.f(r).ltoreq.h.sub.4B .multidot.(g.multidot.r).sup.4 +h.sub.6B .multidot.(g.multidot.r).sup.6(Eq. 24)
for r in a range of 0.ltoreq.r.ltoreq.r.sub.0 (r.sub.0 : radius of the portion of said rod lenses functioning as a lens) for two groups of refractive index distribution coefficients (n.sub.0, g, h.sub.4A, h.sub.6A) and (n.sub.0, g, h.sub.4B, h.sub.6B) that are in the ranges defined by Eq. 14-Eq. 20.
17. The optical imaging system of claim 12, wherein the radius r.sub.0 of the portion of said rod lenses functioning as a lens is in a range of 0.05 mm.ltoreq.r.sub.0 .ltoreq.0.60 mm.
18. The optical imaging system of claim 12, wherein r.sub.0 /R is in the range 0.5.ltoreq.r.sub.0 /R.ltoreq.1.0, wherein r.sub.0 is the radius of the portion of said rod lenses functioning as a lens and 2R is a distance between the optical axis of two neighboring rod lenses.
19. The optical imaging system of claim 12, wherein Z.sub.0 /P is in the range 0.5&lt;Z.sub.0 /P&lt;1.0, wherein Z.sub.0 is a length of a rod lens and P=2.pi./g is a one-pitch length of said rod lenses.
20. The optical imaging system of claim 12, wherein the overlapping degree m that is defined as m=X.sub.0 /2r.sub.0, wherein X.sub.0 is an image radius that said rod lenses project onto the image plane and r.sub.0 is the radius of the portion of said rod lenses functioning as a lens, is in a range of 1.0.ltoreq.m.ltoreq.5.0.
21. The optical imaging system of claim 12, wherein a parallel plane ransparent substrate is arranged so that the object plane is positioned at a front focal position of the rod lens array.
22. The optical imaging system of claim 21, wherein the parallel plane substrate contacts lens surfaces of the rod lens array.
